"""Verify the standalone v1.1 archive. Never generate new scenarios."""
from pathlib import Path
import hashlib
import subprocess
import sys

root=Path(__file__).resolve().parent
if not __debug__ or len(sys.argv)!=1:
    raise SystemExit("Run python -B -X utf8 reproduce.py without optimization")
def verify():
    lines=(root/"evidence.sha256").read_text("utf8").splitlines()
    for line in lines:
        digest,name=line.split("  ",1)
        file=(root/name).resolve()
        assert root in file.parents
        assert hashlib.sha256(file.read_bytes()).hexdigest()==digest,name
    print("Evidence hashes verified:",len(lines),flush=True)
    for script in ("audit.py","analyse.py","crosscheck.py"):
        subprocess.run([sys.executable,"-B","-X","utf8",str(root/script)],check=True,cwd=root)
    print("All v1.1 checks passed.")

if __name__=="__main__":
    verify()
