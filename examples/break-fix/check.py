"""Run Terraform Break/Fix checks in disposable local directories."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
LABS = {"01": "01-output-contract", "02": "02-resource-move", "03": "03-module-cycle"}
TF = os.environ.get("TERRAFORM_BIN", "terraform")
ENV = {
    key: value
    for key, value in os.environ.items()
    if key not in {"TF_DATA_DIR", "TF_WORKSPACE", "TF_LOG", "TF_LOG_PATH"}
    and not key.startswith("TF_CLI_ARGS")
}
ENV.update(TF_IN_AUTOMATION="1", TF_INPUT="0", CHECKPOINT_DISABLE="1")


def terraform(work, *args, check=True):
    result = subprocess.run(
        [TF, *args], cwd=work, env=ENV, text=True, capture_output=True, timeout=60
    )
    if check and result.returncode != 0:
        raise RuntimeError((result.stdout + result.stderr).strip())
    return result


def init(work):
    terraform(work, "init", "-backend=false", "-input=false", "-no-color")


def lab_tests(work, source, name, baseline):
    if (source / "support").exists():
        shutil.copytree(source / "support", work, dirs_exist_ok=True)
    shutil.copytree(source / "checks", work / "tests")
    init(work)
    outcome = terraform(work, "test", "-no-color", check=False)
    if not baseline:
        if outcome.returncode:
            raise RuntimeError((outcome.stdout + outcome.stderr).strip())
        return
    diagnostic = outcome.stdout + outcome.stderr
    expected = "Queue name contract changed." if name == "01" else "Error: Cycle:"
    if not outcome.returncode or expected not in diagnostic:
        raise RuntimeError(f"Expected the untouched starter to fail with: {expected}\n{diagnostic}")


def lab_move(work, source, baseline):
    shutil.copytree(source / "seed", work / "seed")
    seed = work / "seed"
    init(seed)
    terraform(seed, "apply", "-auto-approve", "-input=false", "-no-color")
    shutil.copyfile(seed / "terraform.tfstate", work / "terraform.tfstate")
    init(work)
    terraform(work, "plan", "-input=false", "-no-color", "-out=check.tfplan")
    plan = json.loads(terraform(work, "show", "-json", "check.tfplan").stdout)
    changes = plan.get("resource_changes", [])
    old = "terraform_data.worker"
    new = 'terraform_data.worker["orders"]'
    by_address = {item["address"]: item for item in changes}

    if baseline:
        actions = {item["address"]: item["change"]["actions"] for item in changes}
        if actions != {old: ["delete"], new: ["create"]}:
            raise RuntimeError(f"Expected deletion and recreation from the untouched starter; got {actions}")
        return

    if any(item["change"]["actions"] != ["no-op"] for item in changes):
        actions = [(item["address"], item["change"]["actions"]) for item in changes]
        raise RuntimeError(f"The plan still changes resources: {actions}")
    if by_address.get(new, {}).get("previous_address") != old:
        raise RuntimeError(f"Expected a move from {old} to {new} with no resource changes.")


def run(name, solution, baseline):
    source = ROOT / LABS[name]
    with tempfile.TemporaryDirectory(prefix=f"terraform-break-fix-{name}-") as temp:
        work = Path(temp) / "work"
        shutil.copytree(
            source / ("solution" if solution else "starter"),
            work,
            ignore=shutil.ignore_patterns(
                ".terraform", ".terraform.lock.hcl", "*.tfstate", "*.tfstate.*", "*.tfplan"
            ),
        )
        if name == "02":
            lab_move(work, source, baseline)
        else:
            lab_tests(work, source, name, baseline)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=[*LABS, "all"])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--solution", action="store_true", help="verify the reference fixes")
    mode.add_argument("--baseline", action="store_true", help="verify the untouched starters fail as intended")
    args = parser.parse_args()
    names = list(LABS) if args.lab == "all" else [args.lab]
    failures = 0
    for name in names:
        try:
            run(name, args.solution, args.baseline)
        except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError) as error:
            failures += 1
            print(f"FAIL {LABS[name]}: {error}")
        else:
            label = "expected starter failure reproduced" if args.baseline else "check passed"
            print(f"PASS {LABS[name]}: {label}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
