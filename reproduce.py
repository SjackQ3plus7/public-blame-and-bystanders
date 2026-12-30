"""Verify the archived observations without running the simulation."""
import csv
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
EXTRA = ROOT / "additional"


def check(script, *args):
    print(f"\nChecking {script.name}", flush=True)
    subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(script), *args],
        cwd=script.parent,
        check=True,
    )


def main():
    if not __debug__ or sys.argv[1:]:
        raise SystemExit("Run python -B -X utf8 reproduce.py without optimization or arguments")
    check(ROOT / "check_brief.py", "--traces")
    for script in ("paths_check.py", "forward_check.py", "check_claims.py"):
        check(EXTRA / script)
    with (EXTRA / "逐种子.tsv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert [int(row["seed"]) for row in rows[3:]] == list(range(7294312, 7294316))
    fields = ("pairs", "only_G", "only_P", "pattern", "at_least_3", "exactly_3")
    totals = [sum(int(row[key]) for row in rows[3:]) for key in fields]
    assert totals == [4096, 29, 4, 11, 2, 1], totals
    print("Fixed network: 166 -> 181, strict: same 20 scenarios.")
    print("Four additional batches: 29 gains, 4 losses, 11/4096 qualifying paths.")
    print("Exactly three ordinary replies: 1/4096.")
    check(ROOT / "v1.1" / "reproduce.py")
    print("All checks passed.")


if __name__ == "__main__":
    main()
