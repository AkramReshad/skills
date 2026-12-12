import argparse
import json
from pathlib import Path

import clients
from note_pass import review


def main():
    parser = argparse.ArgumentParser(description="Prune all repository notes with Jev")
    parser.add_argument("--client", choices=clients.NAMES, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    changes = review(clients.load(args.client), Path.cwd(), dry_run=args.dry_run)
    print(json.dumps({"dry_run": args.dry_run, **changes}, indent=2))


if __name__ == "__main__":
    main()
