"""Council bookkeeping. Only accepted responses belong in the stage folders."""

import argparse
import json
import re
import secrets
import shutil
from pathlib import Path


def labels(count):
    return secrets.SystemRandom().sample("ABCDE"[:count], count)


def ballot(text, author, reviews):
    expected = set(reviews) - {author}
    if author not in reviews or not text.strip():
        raise ValueError(f"{author}: unknown reviewer or empty critique")
    if len(expected) == 1:
        return []
    last = text.rstrip().splitlines()[-1]
    if not last.startswith("FINAL RANKING:"):
        raise ValueError(f"{author}: missing final ranking")
    order = [item.strip() for item in last.split(":", 1)[1].split(",")]
    if len(order) != len(expected) or set(order) != expected:
        raise ValueError(f"{author}: expected each of {sorted(expected)} exactly once")
    return order


def responses(run, stage):
    files = {}
    for path in sorted((run / stage).iterdir()):
        if not re.fullmatch(r"[A-E]\.md", path.name):
            raise ValueError(f"Unexpected response file: {path}")
        files[path.stem] = path
    return files


def results(run):
    reviews = responses(run, "stage1")
    points = {label: [] for label in reviews}
    for author, path in responses(run, "stage2").items():
        order = ballot(path.read_text(encoding="utf-8"), author, reviews)
        for rank, label in enumerate(order):
            points[label].append(len(order) - rank - 1)
    scores = {
        label: round(10 * sum(values) / (len(values) * (len(reviews) - 2)), 1)
        if values else None
        for label, values in points.items()
    }
    return {"total": len(reviews), "scores": scores if any(points.values()) else {}}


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
    check = commands.add_parser("check")
    score = commands.add_parser("scores")
    save = commands.add_parser("archive")
    for command in (check, score, save):
        command.add_argument("run", type=Path)
    check.add_argument("author")
    check.add_argument("candidate", type=Path)
    save.add_argument("scratch", type=Path)
    save.add_argument("--failure", help="Reason and run details for a no-verdict report")
    args = parser.parse_args()
    try:
        if args.command == "labels":
            print(" ".join(labels(args.count)))
        elif args.command == "check":
            ballot(args.candidate.read_text(encoding="utf-8"), args.author,
                   responses(args.run, "stage1"))
        elif args.command == "scores":
            print(json.dumps(results(args.run)))
        else:
            archive(args.run, args.scratch, args.failure)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
