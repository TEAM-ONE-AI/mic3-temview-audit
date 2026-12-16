from mic3.validator.discover import dispatch
from mic3.validator.sandbox import Meter,execute
import pytest


def test_isolation():
    code = """import os
for path in ('/etc/passwd','/proc/self/environ','/Users/edu/mic3-temview-audit/README.md','../.env'):
    try: open(path)
    except PermissionError: print('denied')
    else: raise ValueError('read')
print(np.mean([1,3]))
"""
    r=execute(code,None)
    assert r['stdout']=='denied\n'*4+'2.0\n',r


def test_gate_and_limits():
    m=Meter(0)
    assert dispatch(dict(turns=[],arm="none"),dict(action="run_experiment",code="pass"),m)=={"error":"GATE_REFUSED"}
    with pytest.raises(PermissionError):
        m.call(None,"acquire",[],{})
    with pytest.raises(PermissionError):
        m.call(None,"__getattribute__",[],{})
