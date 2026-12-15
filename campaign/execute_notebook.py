"""Re-execute all cells in the current project interpreter and save portable outputs."""
import json
from pathlib import Path
import sys
import tempfile

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager

root = Path(__file__).resolve().parents[1]
path = root / "notebooks/reproduce.ipynb"
nb = nbformat.read(path, as_version=4)
with tempfile.TemporaryDirectory() as work:
    kernel = Path(work) / "audit"
    kernel.mkdir()
    (kernel / "kernel.json").write_text(json.dumps({
        "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
        "display_name": "TEM audit", "language": "python"}))
    km = KernelManager(kernel_name="audit", kernel_spec_manager=KernelSpecManager(kernel_dirs=[work]))
    try:
        NotebookClient(nb, km=km, timeout=900, record_timing=False).execute(cwd=str(root))
    finally:
        if km.has_kernel:
            km.shutdown_kernel(now=True)
nbformat.validate(nb)
nbformat.write(nb, path)
