"""Run each lab and exercise folder in its own process (some labs reuse module names such as bank.py)."""
import subprocess
import sys
from pathlib import Path

failed = []
for lab in sorted(Path(__file__).parent.glob("[el][xa]*_*")):
    print(f"\n===== {lab.name} =====", flush=True)
    if subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=lab).returncode:
        failed.append(lab.name)
print("\nFailed labs:", ", ".join(failed) if failed else "none")
sys.exit(1 if failed else 0)
