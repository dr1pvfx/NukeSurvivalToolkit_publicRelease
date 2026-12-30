"""Run offscreen with Nuke's PySide6. Nuke node access and saved stops are fixtures."""
import os
from pathlib import Path
import sys
import types
from unittest.mock import MagicMock, patch


def check():
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication([])
    node = MagicMock()
    node["Interpolation"].getValue.return_value = 2
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "NukeSurvivalToolkit/python"))
    import NST_compat

    nuke = types.ModuleType("nuke")
    nuke.NUKE_VERSION_MAJOR = 17
    nuke.thisNode = lambda: node
    scripts = types.ModuleType("nukescripts")
    scripts.panels = types.ModuleType("panels")
    scripts.PythonPanel = object
    with patch.dict(sys.modules, nuke=nuke, nukescripts=scripts):
        import ColorGradientUi as ui
        stops = [[1., 0.4, 0.2, 0.42, "", 0.], [1., 0., 0., 1., "", 1.]]
        write = ui.setColorCurve
        with patch.object(ui, "LoadCurveDataX", return_value=stops):
            editor = NST_compat.gradient_widget()
        assert write is ui.setColorCurve
        curves = node.node("ColorLookup1")["lut"].editCurve
        curves.assert_not_called()
        widget = editor.gradientUI
        widget.widget_width, widget.widget_height = 100, 40
        widget.handle_width, widget.widget_top = 5, 5
        first = widget.colorList[0]
        widget.setSelection(first)
        widget.getNearestHandle(0, 65)
        assert len(widget.colorList) == 2
        widget.colorNodeUpdate()
        curves.assert_not_called()
        alpha = first.color.alphaF()
        editor.sat.setValue(110)
        assert first.color.alphaF() == alpha
        assert curves.call_count == 4
        editor.interpolationMenu.setCurrentIndex(1)
        assert curves.call_count == 8
        node["Interpolation"].setValue.assert_called_with(1)
        editor.close()
        app.processEvents()


if __name__ == "__main__":
    check()
    print("Gradient checks passed")
