"""Recompute the evidence in a sealed worker, substituting recorded RPC replies for TEM-view."""
import argparse
import base64
import hashlib
import json
import math
from pathlib import Path
import re
import zlib

from mic3.scientist.api import RATES
from mic3.scientist.bench import digest
from .discover import PIN, action, question
from .sandbox import PUBLIC, execute


def require(ok, message):
    if not ok:
        raise ValueError(message)


def restore(reply, blobs):
    if "arrays" not in reply:
        return reply
    result = dict(reply, arrays={})
    for name, a in reply["arrays"].items():
        sha = a["sha256"]
        require(re.fullmatch("[a-f0-9]{64}",sha), "Invalid blob ID")
        raw = zlib.decompress((blobs/(sha+".z")).read_bytes())
        require(hashlib.sha256(raw).hexdigest()==sha,"Array checksum mismatch")
        result["arrays"][name] = dict(a,raw=base64.b64encode(raw).decode())
    return result


def repeat(t, blobs, legacy_json=False):
    saved = t["result"]
    calls = iter(saved["calls"])
    errors = []

    def rpc(name,args,kwargs):
        c = next(calls, None)
        if c is None or [name,args,kwargs]!=[c["method"],c["args"],c["kwargs"]]:
            errors.append(name)
            raise ValueError("RPC order mismatch")
        return restore(c["response"],blobs)

    req = t["request"]
    actual = execute(req.get("code",req.get("repro_code")),rpc,legacy_json=legacy_json)
    require(not errors and next(calls,None) is None and actual["calls"]==saved["calls"],"RPC mismatch")
    require(actual.get("error")==saved.get("error"),"Worker error differs")
    if "metric" in saved:
        require(math.isclose(saved["metric"],actual["metric"],rel_tol=1e-6,abs_tol=1e-9),"Metric differs")
    return actual.get("stdout")==saved.get("stdout")


def verify(path, rerun=False):
    run = json.loads(path.read_text())
    require(run["pin"]==PIN and digest({k:v for k,v in run.items() if k!="sha256"})==run.get("sha256"),
            "Missing seal or changed transcript")
    require(0 < len(run["turns"])<=18,"Turn limit")
    state = dict(run,turns=[],used=0)
    registry, papers = {}, set()
    experiments, exact, spent, oracles = 0,0,0,0
    for i,t in enumerate(run["turns"]):
        require(digest(question(state))==t["prompt_sha256"],"Prompt mismatch")
        require(digest({k:v for k,v in t.items() if k!="hash"})==t["hash"],"Turn modified")
        req, res, reply = t["request"], t["result"], t["reply"]
        require(reply["model"]==run["model"],"Model mismatch")
        rate = RATES[run["model"]]
        price = sum(a*reply["usage"][b] for a,b in zip(rate,("input_tokens","output_tokens")))
        require(price==reply["micro_usd"],"Cost mismatch")
        spent += price
        if req.get("action")!="invalid":
            require(action(reply["text"])==req,"Action mismatch")
        if "papers" in res:
            require(run["arm"]=="live","Unexpected retrieval")
            papers.update(p["id"] for p in res["papers"])
        if "hypothesis_id" in res:
            require(req["action"]=="register_hypothesis","Not a registration")
            require(res["sha256"]==digest([req,[q["hash"] for q in state["turns"]]]),"Bad registration")
            require(req.get("citation_id") in papers if run["arm"]=="live" else not req.get("citation_id"),
                    "Citation unavailable when registered")
            registry[res["hypothesis_id"]] = req
        if "calls" in res:
            require(req["hypothesis_id"] in registry,"Unregistered experiment")
            require(req["action"] in ("run_experiment","submit_finding"),"Wrong tool")
            for c in res["calls"]:
                if c["method"] not in PUBLIC:
                    require("error" in c["response"],"Non-public method")
                if c["method"]=="acquire" and state["used"]<50:
                    state["used"]+=1
                if c["method"]=="oracle" and "arrays" in c["response"]:
                    oracles+=1
            if "outside" in res:
                require(res["outside"]==(abs(res["metric"])>registry[req["hypothesis_id"]]["tolerance"]),
                        "Wrong threshold")
            if res.get("reproduced"):
                require(req["action"]=="submit_finding" and res["outside"],"Invalid reproduction")
                v=res["metric"]
                require(any(q["request"].get("hypothesis_id")==req["hypothesis_id"]
                            and q["request"]["action"]=="run_experiment" and q["result"].get("outside")
                            and q["result"]["metric"]*v>0
                            and abs(q["result"]["metric"]-v)<=max(registry[req["hypothesis_id"]]["tolerance"],
                                                                   .05*abs(q["result"]["metric"]))
                            for q in state["turns"]),"No matching original experiment")
            experiments+=1
            if rerun:
                # First two nonfinite metrics predate the JSON diagnostic fix mid-campaign.
                legacy = path.name=="sonnet-none.json" and i+1 in (10,11)
                exact+=int(repeat(t,path.parent/"arrays",legacy))
        require(state["used"]==t["used"] and oracles<=2,"Meter mismatch")
        state["turns"].append(t)
    require(run["used"]==state["used"],"Final cost mismatch")
    return dict(acquisitions=state["used"],oracles=oracles,registrations=len(registry),experiments=experiments,
                exact_stdout=exact if rerun else None,micro_usd=spent)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path,nargs="?",default=Path("results/validator"))
    p.add_argument("--execute",action="store_true",help="Recompute using only recorded arrays in locked workers")
    args=p.parse_args()
    for path in sorted(args.directory.glob("*.json")):
        if path.name != "scorecard.json":
            print(path.name,verify(path,args.execute),flush=True)
