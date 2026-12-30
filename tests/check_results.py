"""Validate completed captures and their logs without importing Nuke."""
import argparse
import ast
import hashlib
import json
import math
from pathlib import Path
import re

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent / "NukeSurvivalToolkit"
DEMO = "NST_UVEditor_demo_clean.nk"
RANDOM = {"Random_every_frame.nk", "Random_every_pixel.nk"}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read(path, key="file", upstream=False, *, version):
    rows = {}
    for line in path.read_text().splitlines():
        row = json.loads(line)
        name = row[key]
        require(name not in rows and row["version"] == version, (path, name))
        rows[name] = row
    if not upstream:
        current = None
        for line in path.with_suffix(".log").read_text(errors="replace").splitlines():
            if line.startswith(("PROBE ", "ACTION ")):
                current = line.split(" ", 1)[1]
            if current == DEMO and re.search(r"ERROR: ReadGeo\d+: (?:\./Trex_UVtile_skin\.abc: )?No such file or directory$", line):
                continue
            require(not re.search(r"Traceback \(|ERROR:|[a-zA-Z]Error:", line), (current, line))
    return rows


def verify(args):
    tools = {p.name: p for p in [*ROOT.glob("gizmos/*.gizmo"), *ROOT.glob("nk_files/*.nk")]}
    rows = read(args.audit, version=args.version)
    require(rows.keys() == tools.keys(), rows.keys() ^ tools.keys())
    for name, row in rows.items():
        require(row.get("phase") == "done" and not row.get("error"), name)
        require(not row["syntax"] and "difference" not in row and "added" not in row, name)
        require(row["sha256"] == hashlib.sha256(tools[name].read_bytes()).hexdigest(), name)
        missing = set(row["missing"])
        if name == DEMO and missing:
            require(missing <= {"ReadGeo" + i for i in "1234589"}, missing)
            print("External UV demo geometry required by", len(missing), "nodes")
        else:
            require(not missing, (name, missing))
    print(len(rows), "graphs,", sum(r["nodes"] for r in rows.values()), "nodes,",
          sum(r["callbacks"] for r in rows.values()), "Python snippets")
    actions = read(args.actions, "test", version=args.version)
    expected = {f.name for f in ast.parse((TESTS / "nuke_actions.py").read_text()).body
                if isinstance(f, ast.FunctionDef) and f.name.startswith("test_")}
    require(actions.keys() == expected, actions.keys() ^ expected)
    for name, action in actions.items():
        require(not action.get("error"), action)
    print(len(actions), "action checks")
    pixels = read(args.pixels, version=args.version)
    cases = set((TESTS / "pixel_cases.txt").read_text().splitlines())
    require(set(pixels) <= set(tools) and {Path(n).stem for n in pixels} == cases, "Incomplete pixel run")
    sampled = 0
    for name, row in pixels.items():
        require(not row.get("exception") and not row.get("error"), name)
        if "skip" in row:
            continue
        require(row["channels"] and len(row["samples"]) == 6 * len(row["channels"]), name)
        require(all(math.isfinite(v) for v in row["samples"]), name)
        sampled += 1
    print(sampled, "sampled files,", len(pixels) - sampled, "skipped fixtures")
    if args.baseline:
        before = read(args.baseline, upstream=True, version=args.version)
        require(before.keys() == rows.keys(), "Incomplete upstream run")
        matched = 0
        for name, row in before.items():
            if name == "NST_X_Aton_Examples.nk" and row.get("error"):
                continue
            require(row["phase"] == "done" and row["topology"] == rows[name]["topology"], name)
            matched += 1
        print(matched, "matching upstream graphs")
    if args.reference:
        before = read(args.reference, upstream=True, version=args.version)
        require(before.keys() == pixels.keys(), "Incomplete reference samples")
        count = values = 0
        for name, row in pixels.items():
            ref = before[name]
            require(ref.get("skip") == row.get("skip") and ref.get("channels") == row.get("channels"), name)
            if name in RANDOM or "skip" in row:
                continue
            require(ref == row, name)
            count += 1
            values += len(row["samples"])
        print(count, "deterministic matches,", values, "identical values")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("audit", "actions", "pixels", "--baseline", "--reference"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--version", choices=("15.0v1", "17.1v2"), default="17.1v2")
    verify(parser.parse_args())
