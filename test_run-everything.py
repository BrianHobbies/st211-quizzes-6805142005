import subprocess
import sys
from pathlib import Path

failed = []
root = Path(__file__).parent
folders = sorted(root.glob("[el][xa]*_*")) + [root / "st211-midterm--Stratofortress-main"] + [root / "lab04--group-Stratofortress_groupWork"]
for lab in folders:
    print(f"\n===== {lab.name} =====", flush=True)
    if subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=lab).returncode:
        failed.append(lab.name)
print("\nFailed labs:", ", ".join(failed) if failed else "none")
sys.exit(1 if failed else 0)
