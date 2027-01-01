"""Council bookkeeping. Only accepted responses belong in the stage folders."""

import argparse
import re
import secrets
import shutil
from pathlib import Path


def labels(count):
    return secrets.SystemRandom().sample("ABCDE"[:count], count)


def responses(run, stage):
    files = {}
    for path in sorted((run / stage).iterdir()):
        if not re.fullmatch(r"[A-E]\.md", path.name):
            raise ValueError(f"Unexpected response file: {path}")
        files[path.stem] = path
    return files


def archive(run, scratch, failure=None):
    for stage in ("stage1", "stage2"):
        destination = scratch / stage
        destination.mkdir(exist_ok=True)
        for path in responses(run, stage).values():
            shutil.copyfile(path, destination / path.name)
    if failure is not None:
        with (scratch / "verdict.md").open("xb") as report:
            report.write(f"# No chair verdict\n\n{failure}\n".encode())
            for label, path in responses(scratch, "stage1").items():
                report.write(f"\n## Review {label}\n\n".encode())
                report.write(path.read_bytes())
            report.write(f"\n\nFull transcript: `{scratch}`\n".encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("labels").add_argument("count", type=int, choices=range(2, 6))
    save = commands.add_parser("archive")
    save.add_argument("run", type=Path)
    save.add_argument("scratch", type=Path)
    save.add_argument("--failure", help="Reason and run details for a no-verdict report")
    args = parser.parse_args()
    try:
        if args.command == "labels":
            print(" ".join(labels(args.count)))
        else:
            archive(args.run, args.scratch, args.failure)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
