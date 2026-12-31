#!/usr/bin/env python3
"""Run the three PUI89 coconut research volumes concurrently on local CPU.

This is an execution orchestrator, not a new scientific method. It invokes the
existing frozen benchmark runners without changing their protocols, writes one
immutable JSON result per campaign, and creates a SHA-256 evidence manifest.
A failed job is retained as a failure; it is never silently treated as PASS.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import platform
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))


def _run_job(job: dict[str, Any]) -> dict[str, Any]:
    """Worker entry point; imports happen inside the process for isolation."""
    name = job["name"]
    seed = job["seed"]
    if name == "C01_appearance":
        from run_v1_3d_benchmark import run
        result = run(families=job["families"], seed=seed)
    elif name == "C02_depth_nominal":
        from run_v2_depth_stress import run
        result = run(families=job["families"], seed=seed,
                     depth_sigma_m=0.005, dropout=0.05)
    elif name == "C02_depth_stress":
        from run_v2_depth_stress import run
        result = run(families=job["families"], seed=seed,
                     depth_sigma_m=0.020, dropout=0.25)
    elif name == "C03_dynamic_planners":
        from run_v3_planner_comparison import run
        result = run(scenarios=job["scenarios"], seed=seed)
    elif name == "C03_dynamic_retreat":
        from run_dynamic_retreat_campaign import run_campaign
        result = run_campaign(count=job["scenarios"], seed=seed)
    elif name == "C03_compound_faults":
        from run_compound_fault_campaign import run
        rows, summary = run(count=job["scenarios"], seed=seed,
                            max_faults=job["max_faults"])
        result = {"summary": summary, "scenario_log": rows}
    else:
        raise ValueError(f"Unknown campaign: {name}")
    return result


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    """Write JSON through a same-directory temporary file, then atomically replace."""
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_jobs(args: argparse.Namespace) -> list[dict[str, Any]]:
    """Stable job contract: same seed/config always yields same campaigns."""
    return [
        {"name": "C01_appearance", "seed": args.seed,
         "families": args.v1_families},
        {"name": "C02_depth_nominal", "seed": args.seed + 10,
         "families": args.v2_families},
        {"name": "C02_depth_stress", "seed": args.seed + 11,
         "families": args.v2_families},
        {"name": "C03_dynamic_planners", "seed": args.seed + 20,
         "scenarios": args.v3_scenarios},
        {"name": "C03_dynamic_retreat", "seed": args.seed + 21,
         "scenarios": args.v3_scenarios, "max_faults": 4},
        {"name": "C03_compound_faults", "seed": args.seed + 22,
         "scenarios": args.v3_scenarios, "max_faults": 4},
    ]


def execute(args: argparse.Namespace) -> int:
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    jobs = build_jobs(args)
    manifest: dict[str, Any] = {
        "schema": "pui89.three-volume.parallel-fasttrack.v1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "seed_policy": "fixed master seed with deterministic per-campaign offsets",
        "master_seed": args.seed,
        "execution": {
            "mode": "local_cpu_process_pool",
            "workers": args.workers,
            "jobs": len(jobs),
            "python": sys.version,
            "platform": platform.platform(),
            "cpu_count": os.cpu_count(),
        },
        "protocol": {
            "v1_families": args.v1_families,
            "v2_families_per_condition": args.v2_families,
            "v3_scenarios_per_campaign": args.v3_scenarios,
            "v2_nominal": {"depth_sigma_m": 0.005, "dropout": 0.05},
            "v2_stress": {"depth_sigma_m": 0.020, "dropout": 0.25},
        },
        "campaigns": [],
        "overall_status": "RUNNING",
        "interpretation": (
            "Synthetic simulator evidence only. This run does not establish "
            "biological ground truth, field performance, product reachability, "
            "physical safety, conformity, certification, or journal readiness."
        ),
    }
    started = time.monotonic()
    failures = 0
    with concurrent.futures.ProcessPoolExecutor(
        max_workers=args.workers
    ) as pool:
        future_to_job = {pool.submit(_run_job, job): job for job in jobs}
        for future in concurrent.futures.as_completed(future_to_job):
            job = future_to_job[future]
            entry: dict[str, Any] = {
                "campaign": job["name"], "seed": job["seed"],
                "status": "FAILED",
            }
            try:
                result = future.result()
                result_path = output / f"{job['name']}.json"
                _atomic_write_json(result_path, result)
                entry.update({
                    "status": "COMPLETED",
                    "result_file": result_path.name,
                    "result_bytes": result_path.stat().st_size,
                    "sha256": _sha256(result_path),
                })
            except Exception as exc:  # preserve each failed campaign explicitly
                failures += 1
                entry.update({
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                    "traceback": traceback.format_exc(),
                })
            manifest["campaigns"].append(entry)
            manifest["campaigns"].sort(key=lambda item: item["campaign"])
            manifest["overall_status"] = (
                "FAILED" if failures else
                ("RUNNING" if len(manifest["campaigns"]) < len(jobs) else "COMPLETED")
            )
            _atomic_write_json(output / "EVIDENCE_MANIFEST.json", manifest)
            print(f"{entry['status']}: {job['name']}", flush=True)

    manifest["elapsed_seconds"] = round(time.monotonic() - started, 3)
    manifest["overall_status"] = "FAILED" if failures else "COMPLETED"
    manifest["completed_campaigns"] = sum(
        item["status"] == "COMPLETED" for item in manifest["campaigns"]
    )
    manifest["failed_campaigns"] = failures
    manifest_path = output / "EVIDENCE_MANIFEST.json"
    _atomic_write_json(manifest_path, manifest)
    manifest_hash = _sha256(manifest_path)
    (output / "EVIDENCE_MANIFEST.sha256").write_text(
        manifest_hash + "  EVIDENCE_MANIFEST.json\n", encoding="utf-8"
    )
    manifest["manifest_sha256"] = manifest_hash
    print(json.dumps({
        "overall_status": manifest["overall_status"],
        "completed_campaigns": manifest["completed_campaigns"],
        "failed_campaigns": failures,
        "elapsed_seconds": manifest["elapsed_seconds"],
        "manifest": str(manifest_path),
        "manifest_sha256": manifest["manifest_sha256"],
    }, indent=2))
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20270101)
    parser.add_argument("--workers", type=int, default=3,
                        help="Concurrent local processes; default 3 to limit RAM pressure.")
    parser.add_argument("--v1-families", type=int, default=300)
    parser.add_argument("--v2-families", type=int, default=180)
    parser.add_argument("--v3-scenarios", type=int, default=500)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    if args.seed < 0 or args.workers < 1:
        parser.error("--seed must be non-negative and --workers at least 1")
    if args.v1_families < 30 or args.v2_families < 30:
        parser.error("V1/V2 families must be at least 30")
    if args.v3_scenarios < 20:
        parser.error("V3 scenarios must be at least 20")
    if args.output is None:
        args.output = (TOOLS_DIR.parent / "artifacts" /
                       f"parallel-fasttrack-{args.seed}")
    return execute(args)


if __name__ == "__main__":
    raise SystemExit(main())
