#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from common import OUTPUT_ROOT, ensure_absolute_workspace, write_json

ROOT = Path(__file__).resolve().parent
REPORT_PATH = OUTPUT_ROOT / "verification" / "verify-integration.report.json"


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def run(script: str, *args: str) -> None:
    subprocess.run(["python3", str(ROOT / script), *args], check=True)


def probe_health(base_url: str, timeout_sec: int) -> dict:
    url = f"{base_url.rstrip('/')}/api/health"
    request = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(request, timeout=timeout_sec) as response:
        raw = response.read().decode("utf-8", errors="replace")
        body = json.loads(raw)
        return {
            "status": "pass",
            "url": url,
            "httpStatus": response.status,
            "responseBody": body,
        }


def write_report(report: dict) -> None:
    write_json(REPORT_PATH, report)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("workspace", help="Absolute workspace path")
    parser.add_argument("--base-url", default="http://127.0.0.1:3100")
    parser.add_argument("--company-id", default="")
    parser.add_argument("--api-token", default="")
    parser.add_argument("--timeout-sec", type=int, default=3)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--skip-live", action="store_true")
    args = parser.parse_args(argv[1:])

    workspace = str(ensure_absolute_workspace(args.workspace))
    report = {
        "generatedAt": now_iso(),
        "workspace": workspace,
        "baseUrl": args.base_url,
        "commands": {
            "offline": f"bash adapters/paperclip/provision-offline.sh {workspace}",
            "liveApply": (
                "bash adapters/paperclip/apply-provisioning-plan.sh "
                f"--base-url {args.base_url} --company-id <company-id> --apply"
            ),
        },
        "offline": {"status": "pending"},
        "live": {"status": "pending"},
        "overallStatus": "pending",
    }

    try:
        run("orchestrate_offline.py", workspace)
        report["offline"] = {
            "status": "pass",
            "message": "Offline pipeline completed and validation passed.",
        }
    except subprocess.CalledProcessError as exc:
        report["offline"] = {
            "status": "fail",
            "message": "Offline pipeline failed.",
            "returnCode": exc.returncode,
        }
        report["overallStatus"] = "fail"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 1

    if args.skip_live:
        report["live"] = {
            "status": "skipped",
            "message": "Live verification skipped by --skip-live.",
        }
        report["overallStatus"] = "pass-offline-only"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 0

    try:
        health = probe_health(args.base_url, args.timeout_sec)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError) as exc:
        report["live"] = {
            "status": "needs-user-step",
            "message": "Live endpoint is not reachable from this execution context.",
            "probeError": str(exc),
            "recommendedUserStep": {
                "runFromHostShell": (
                    "bash adapters/paperclip/apply-provisioning-plan.sh "
                    f"--base-url {args.base_url} --company-id <company-id> --apply"
                ),
                "expectedArtifacts": [
                    str((OUTPUT_ROOT / "provisioning" / "apply-preview.json").resolve()),
                    str((OUTPUT_ROOT / "provisioning" / "last-apply.json").resolve()),
                ],
            },
        }
        report["overallStatus"] = "partial-needs-user-step"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 2

    report["live"]["probe"] = health

    if not args.apply:
        report["live"]["status"] = "pass-connectivity-only"
        report["live"]["message"] = "Live endpoint connectivity passed. Use --apply to run live create-agent verification."
        report["overallStatus"] = "pass"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 0

    if not args.company_id:
        report["live"] = {
            "status": "needs-user-step",
            "message": "--apply requires --company-id.",
            "recommendedUserStep": {
                "runFromHostShell": (
                    "bash adapters/paperclip/apply-provisioning-plan.sh "
                    f"--base-url {args.base_url} --company-id <company-id> --apply"
                )
            },
        }
        report["overallStatus"] = "partial-needs-user-step"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 2

    apply_args = [
        "--base-url",
        args.base_url,
        "--company-id",
        args.company_id,
        "--apply",
    ]
    if args.api_token:
        apply_args.extend(["--api-token", args.api_token])

    try:
        run("apply_plan.py", *apply_args)
    except subprocess.CalledProcessError as exc:
        report["live"] = {
            "status": "fail",
            "message": "Live apply failed.",
            "returnCode": exc.returncode,
            "resultArtifact": str((OUTPUT_ROOT / "provisioning" / "last-apply.json").resolve()),
        }
        report["overallStatus"] = "fail"
        write_report(report)
        print(f"Generated: {REPORT_PATH}")
        return 1

    report["live"] = {
        "status": "pass",
        "message": "Live apply passed.",
        "resultArtifacts": [
            str((OUTPUT_ROOT / "provisioning" / "apply-preview.json").resolve()),
            str((OUTPUT_ROOT / "provisioning" / "last-apply.json").resolve()),
        ],
    }
    report["overallStatus"] = "pass"
    write_report(report)
    print(f"Generated: {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
