"""`bbx` command line. Owner: integrator.

    uv run bbx verify                          contracts + module status        (works)
    uv run bbx demo --scenario mini --budget 6 closed-loop episode + trace     (R-06)
    uv run bbx eval --n-worlds 50 --budget 8   baselines -> docs/RESULTS.md    (R-07)
"""

from __future__ import annotations

import argparse
import sys

from .verify import verify


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="bbx")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("verify", help="contract self-check + module status")

    p_demo = sub.add_parser("demo", help="run one closed-loop episode")
    p_demo.add_argument("--scenario", default="mini")
    p_demo.add_argument("--budget", type=int, default=6)
    p_demo.add_argument("--seed", type=int, default=0)

    p_eval = sub.add_parser("eval", help="run baselines and write docs/RESULTS.md")
    p_eval.add_argument("--n-worlds", type=int, default=50)
    p_eval.add_argument("--budget", type=int, default=8)
    p_eval.add_argument("--seed", type=int, default=0)
    p_eval.add_argument("--out", default="docs/RESULTS.md")

    args = ap.parse_args(argv)
    if args.cmd == "verify":
        return verify()
    if args.cmd == "demo":
        from .loop import run_episode  # noqa: F401

        raise NotImplementedError("R-06 (integrator): bbx demo")
    if args.cmd == "eval":
        from .evals import run_eval

        run_eval(n_worlds=args.n_worlds, budget=args.budget, seed=args.seed, out=args.out)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
