"""Run only with Nuke -t on an empty, disposable graph. See docs/TESTING.md."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import traceback
import warnings

import nuke

ROOT = Path(__file__).resolve().parents[1] / "NukeSurvivalToolkit"
TARGET = os.environ.get("NST_VERSION", "17.1v2")
OUT = Path(os.environ["NST_OUTPUT"])
if nuke.GUI or nuke.allNodes() or nuke.NUKE_VERSION_STRING != TARGET:
    raise RuntimeError("Expected an empty terminal session of Nuke " + TARGET)
if os.getenv("NST_UPSTREAM"):
    # The upstream release registers these only in GUI menu.py.
    for folder in ("python", "gizmos", "images", "nk_files"):
        nuke.pluginAddPath(str(ROOT / folder))
import NST_helper

assert Path(NST_helper.__file__).resolve().parent == ROOT / "python"
fmt = nuke.addFormat("64 48 1 NST_probe")
CALLBACKS = {"autolabel", "onUserCreate", "onCreate", "onDestroy", "knobChanged", "updateUI", "onScriptLoad",
             "onScriptSave", "onScriptClose", "beforeRender", "afterRender",
             "beforeFrameRender", "afterFrameRender"}


def inventory():
    return sorted((ROOT / "gizmos").glob("*.gizmo")) + sorted((ROOT / "nk_files").glob("*.nk"))


def create(path):
    if b"<<<replace>>>" in path.read_bytes():
        NST_helper.filepathCreateNode(path.stem if path.suffix == ".gizmo" else str(path))
    elif path.suffix == ".gizmo":
        nuke.createNode(path.stem, inpanel=False)
    else:
        nuke.nodePaste(str(path))
    roots = nuke.allNodes()
    if not roots:
        raise RuntimeError("No nodes created")
    return roots


def graph():
    return sorted((node.fullName(), node.Class(),
                   [(i, node.input(i).fullName()) for i in range(node.inputs()) if node.input(i)])
                  for node in nuke.allNodes(recurseGroups=True))


def inspect(row):
    nodes = nuke.allNodes(recurseGroups=True)
    row["nodes"] = len(nodes)
    row["classes"] = sorted({n.Class() for n in nodes})
    row["callbacks"] = 0
    row["syntax"] = []
    row["missing"] = []
    for node in nodes:
        for name, knob in node.knobs().items():
            if name == "file" and knob.Class() == "File_Knob":
                path = knob.value()
                if path and ("<<<replace>>>" in path or not Path(path).is_file()):
                    row["missing"].append(node.fullName())
            if name not in CALLBACKS and knob.Class() not in ("PyScript_Knob", "PyCustom_Knob"):
                continue
            code = knob.value()
            if isinstance(code, str) and code.strip():
                row["callbacks"] += 1
                try:
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore", SyntaxWarning)
                        compile(code, name, "exec")
                except SyntaxError as exc:
                    row["syntax"].append([node.fullName(), name, exc.lineno, exc.msg])


def check(path, scratch):
    row = dict(file=path.name, version=nuke.NUKE_VERSION_STRING, python=sys.version.split()[0],
               sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    nuke.root()["format"].setValue(fmt)
    nuke.root()["last_frame"].setValue(3)
    try:
        row["phase"] = "create"
        create(path)
        row["phase"] = "inspect"
        inspect(row)
        before = graph()
        row["topology"] = hashlib.sha256(json.dumps(before).encode()).hexdigest()
        row["phase"] = "save"
        script = str(scratch / (path.stem + ".nk"))
        nuke.scriptSaveAs(script, overwrite=1)
        print("CLEAR", path.name, flush=True)
        nuke.scriptClear()
        print("REOPEN", path.name, flush=True)
        row["phase"] = "reopen"
        nuke.scriptOpen(script)
        after = graph()
        if before != after:
            row["difference"] = [x for x in before if x not in after][:4]
            row["added"] = [x for x in after if x not in before][:4]
        row["phase"] = "done"
    except Exception:
        row["error"] = traceback.format_exc()
    return row


if __name__ == "__main__":
    selected = os.getenv("NST_ONLY", "").split()
    with tempfile.TemporaryDirectory() as work, OUT.open("x", encoding="utf-8") as stream:
        tools = inventory()
        if set(selected) - {p.stem for p in tools}:
            raise ValueError("Unknown tool in NST_ONLY")
        for path in tools:
            if selected and path.stem not in selected:
                continue
            print("PROBE", path.name, flush=True)
            result = check(path, Path(work))
            stream.write(json.dumps(result) + "\n")
            stream.flush()
            print("CLOSE", path.name, flush=True)
            nuke.scriptClear()
