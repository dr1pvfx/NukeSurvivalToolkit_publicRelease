"""Exercise both toolbar configurations without launching Nuke or invoking commands."""
import ast
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / "NukeSurvivalToolkit"


class Toolbar:
    def __init__(self):
        self.items = []

    def addMenu(self, *args, **kwargs):
        return self

    def addSeparator(self, *args, **kwargs):
        pass

    def addCommand(self, label, action, *args, **kwargs):
        self.items.append((label, action))


def catalog(expressions=True, root=ROOT):
    menu = Toolbar()
    nuke = types.SimpleNamespace(menu=lambda _: menu, pluginAddPath=lambda _: None, load=lambda _: None)
    mocks = {p.stem: types.ModuleType(p.stem) for p in (ROOT / 'python').glob('*.py')}
    mocks["NST_compat"].gradient_module = lambda: mocks["ColorGradientUi"]
    mocks["NST_VectorTracker"] = types.SimpleNamespace(J_VTT_Track=None, J_VTT_AddTracker=None, J_VTT_Export=None)
    source = (ROOT / 'menu.py').read_text(encoding="utf-8")
    if expressions:
        source = source.replace("LOAD_EXPRESSION_MENU = False", "LOAD_EXPRESSION_MENU = True")
    with patch.dict(sys.modules, nuke=nuke, **mocks):
        exec(compile(source, "menu.py", "exec"), {"__file__": str(root / "menu.py")})
    files = {}
    for label, action in menu.items:
        expr = ast.parse(action).body[0].value
        if expr.func.attr in ('createNode', 'nodePaste', 'filepathCreateNode'):
            arg = ast.literal_eval(expr.args[0])
            file = Path(arg).name if arg.endswith('.nk') else arg.removesuffix('.gizmo') + '.gizmo'
            files.setdefault(file, []).append(label)
            if arg.endswith('.nk'):
                assert Path(arg).parent == root / "nk_files", arg
    return files


class TestCatalog(unittest.TestCase):
    def test_registered_tools_exist_with_exact_case(self):
        shipped = {p.name for p in ROOT.glob("gizmos/*.gizmo")} | {p.name for p in ROOT.glob("nk_files/*.nk")}
        enabled = set(catalog())
        default = set(catalog(False))
        self.assertLess(default, enabled)
        self.assertFalse(enabled - shipped, sorted(enabled - shipped))

    def test_quoted_path(self):
        self.assertEqual(catalog(root=Path('/tmp/Jones\' "NST"')), catalog())


if __name__ == "__main__":
    unittest.main()
