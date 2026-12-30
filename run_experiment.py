"""Run an original research script in an isolated seeded subprocess."""
import argparse
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
SCRIPTS = {
    "milp": "milp.py",
    "ga": "genetic_algorithm.py",
    "greedy": "greedy.py",
    "hard": "hard_slicing.py",
    "milp-smoke": "../scripts/smoke_milp.py",
}
WORKER = """
import random, runpy, sys
import numpy as np
seed = int(sys.argv[2])
random.seed(seed)
np.random.seed(seed % 2**32)
runpy.run_path(sys.argv[1], run_name="__main__")
"""


def run(method, seed, timeout, output):
    output.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    env["PYTHONHASHSEED"] = str(seed % 2**32)
    env["PYTHONUNBUFFERED"] = "1"
    command = [sys.executable, "-c", WORKER, str(ROOT / "algorithms" / SCRIPTS[method]), str(seed)]
    log_path = output / f"{method}.log"
    start = time.perf_counter()
    code = None
    status = "timeout"
    with log_path.open("w", encoding="utf-8") as log:
        try:
            proc = subprocess.run(command, cwd=output.resolve(), env=env, stdout=log,
                                  stderr=subprocess.STDOUT, timeout=timeout, check=False)
            code = proc.returncode
            status = "completed" if code == 0 else "failed"
        except subprocess.TimeoutExpired:
            log.write(f"\n[Runner stopped after {timeout} seconds.]\n")
    metadata = {"method": method, "seed": seed, "status": status, "exit_code": code,
                "time_limit_seconds": timeout, "elapsed_seconds": round(time.perf_counter()-start, 3),
                "python": platform.python_version(), "log": log_path.name,
                "note": "Original method-specific settings are retained; these are not matched comparative experiments."}
    (output / f"{method}.json").write_text(json.dumps(metadata, indent=2)+"\n", encoding="utf-8")
    print(f"{method}: {status}; log: {log_path}")
    return status


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--method", choices=SCRIPTS, required=True)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--timeout", type=int, default=180)
    p.add_argument("--output-dir", type=Path, default=ROOT/"results"/"generated")
    args = p.parse_args()
    if args.timeout <= 0:
        p.error("--timeout must be positive")
    sys.exit(0 if run(args.method, args.seed, args.timeout, args.output_dir) == "completed" else 1)
