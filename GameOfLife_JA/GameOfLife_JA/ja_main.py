import argparse, sys, os
from ja_board import JABoard
from ja_rules import ja_get_registered_rules
from ja_errors import JAPatternParseError

def ja_parse_args(argv=None):
    p = argparse.ArgumentParser(description="JA Conway's Game of Life — modular simulator")
    p.add_argument("rows", type=int, help="Number of rows") 
    p.add_argument("cols", type=int, help="Number of cols")
    p.add_argument("--pattern", "-p", help="Path to pattern file to load", default=None)
    p.add_argument("--rule", "-r", help="Rule name", default="conway", choices=ja_get_registered_rules())
    p.add_argument("--steps", "-n", type=int, default=10, help="Number of generations to run")
    p.add_argument("--wrap", action="store_true", help="Enable toroidal wrapping")
    p.add_argument("--log", help="Path to log file of ASCII boards", default=None)
    p.add_argument("--snapshot-every", type=int, default=0, help="Write snapshot files every N steps into --outdir")
    p.add_argument("--outdir", default="snapshots", help="Directory for snapshots")
    return p.parse_args(argv)

def ja_main(argv=None):
    args = ja_parse_args(argv)
    b = JABoard(args.rows, args.cols, wrap=args.wrap)

    if args.pattern:
        try:
            b.ja_load_pattern(args.pattern)
        except JAPatternParseError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 2

    log_f = None
    if args.log:
        log_f = open(args.log, "w", encoding="utf-8")

    if args.snapshot_every > 0:
        os.makedirs(args.outdir, exist_ok=True)

    for step in range(args.steps):
        if log_f:
            log_f.write(f"Generation {b.generation}\n")
            log_f.write(b.ja_pretty_print() + "\n\n")
        if args.snapshot_every > 0 and (step % args.snapshot_every == 0):
            out_path = os.path.join(args.outdir, f"gen_{b.generation:05d}.txt")
            b.ja_save_snapshot(out_path)
        b.ja_step(rule=args.rule)

    if log_f:
        log_f.write(f"Generation {b.generation}\n")
        log_f.write(b.ja_pretty_print() + "\n")
        log_f.close()

    print(b.ja_pretty_print())
    return 0

if __name__ == "__main__":
    raise SystemExit(ja_main())
