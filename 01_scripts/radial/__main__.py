import argparse
import json
from pathlib import Path
from .export import diagnostic, encode, export
from .program import Options

parser = argparse.ArgumentParser(description="RAD-01. Output directory must be new.")
parser.add_argument("action", choices=["refs", "single", "batch"])
parser.add_argument("output", type=Path)
parser.add_argument("--seed", type=int, default=0)
parser.add_argument("--count", type=int, default=100)
parser.add_argument("--mode", choices=["scene", "group"], default="group")
parser.add_argument("--val", type=float, default=.2)
parser.add_argument("--budget", type=int, default=12)
parser.add_argument("--options", type=json.loads, default={})
parser.add_argument("--policy", type=json.loads, help="RAD-02 JSON, {} enables defaults")
parser.add_argument("--morph",type=json.loads,help="RAD-03 controls as JSON")
args = parser.parse_args()
from .calibration import Policy
policy = Policy(**args.policy) if args.policy is not None else None
if args.morph is not None:
    from .morph import Morph
    if policy or args.action=="refs":
        parser.error("use --morph alone with single or batch")
    policy = Morph(**args.morph)
options = Options(**args.options)
if args.action == "refs":
    args.output.mkdir(parents=True)
    for i in range(4):
        print(encode(diagnostic(args.output / f"P{i}", ref=f"P{i}",policy=policy)))
elif args.action == "single":
    print(encode(diagnostic(args.output, args.seed, options, budget=args.budget,policy=policy)))
else:
    report = export(args.output, args.count, args.seed, options, args.mode, args.val, args.budget,policy)
    print(encode(report))
    raise SystemExit(0 if report["complete"] else 1)
