"""Small adapters for upstream helpers with their own redistribution notices."""
from types import SimpleNamespace
from time import perf_counter


def stickit():
    import NST_stickit as module

    # These are the only string/time calls in the upstream module. Never patch
    # Python's shared standard library modules or reload artist sessions.
    if not hasattr(module.string, "split"):
        module.string = SimpleNamespace(split=str.split)
    if not hasattr(module.time, "clock"):
        module.time = SimpleNamespace(clock=perf_counter)
    return module


def gradient_widget():
    """Build the existing widget, keeping selection out of the color edit path."""
    import nuke
    ui = gradient_module()
    QColor = ui.QtGui.QColor

    class Editor(ui.Example):
        def updateSlider(self, color):
            for slider, value in ((self.hue, color.hsvHueF()),
                                  (self.sat, color.hsvSaturationF()),
                                  (self.lum, color.valueF())):
                blocked = slider.blockSignals(True)
                try:
                    slider.setValue(round(max(0, value) * 255))
                finally:
                    slider.blockSignals(blocked)

        def sliderUpdate(self):
            for stop in self.gradientUI.colorList:
                if stop.selected:
                    rgb = [slider.value() / 255 for slider in (self.hue, self.sat, self.lum)]
                    self.gradientUI.sliderUpdate(QColor.fromHsvF(*rgb, stop.color.alphaF()))
                    return

    node = nuke.thisNode()
    # The upstream constructor tries to commit each partially loaded stop.
    # Limit the guard to the new editor while it is being built on the UI thread.
    write = ui.setColorCurve

    def initializing(lookup, colors, owner, editor):
        if not isinstance(editor, Editor):
            write(lookup, colors, owner, editor)

    ui.setColorCurve = initializing
    try:
        editor = Editor(None, node)
    finally:
        ui.setColorCurve = write

    widget = editor.gradientUI
    update = widget.colorNodeUpdate

    def signature():
        return (editor.interpolationMenu.currentIndex(),
                [(stop.position, stop.color.getRgbF()) for stop in widget.colorList])

    previous = signature()

    def commit(*_):
        nonlocal previous
        current = signature()
        if previous != current:
            update()
            node["Interpolation"].setValue(current[0])
            previous = current

    editor.interpolationMenu.currentIndexChanged.disconnect(update)
    editor.interpolationMenu.currentIndexChanged.connect(commit)
    widget.colorNodeUpdate = commit
    hit_test = widget.getNearestHandle

    def choose(x, y, dc=False):
        if not widget.colorList or widget.widget_width <= 0:
            return False
        delete_y = widget.widget_top + 15 + widget.widget_height + widget.handle_width
        if len(widget.colorList) <= 2 and abs(y - delete_y) <= widget.handle_width:
            return False
        return hit_test(x, y, dc)

    widget.getNearestHandle = choose
    return editor


class GradientKnob:
    def makeUI(self):
        self.instance = gradient_widget()
        return self.instance


"""Use Nuke's bundled Qt binding without changing the original gradient module on disk."""
from functools import lru_cache


@lru_cache(maxsize=1)
def gradient_module():
    import nuke

    if nuke.NUKE_VERSION_MAJOR >= 16:
        import ColorGradientUi
        return ColorGradientUi

    import builtins
    import importlib.util
    from pathlib import Path
    from types import SimpleNamespace
    import PySide2
    from PySide2 import QtGui, QtCore, QtWidgets

    # Resolve just the four Qt imports of this module, without touching sys.modules
    # or the application's import hooks. QAction moved to QtGui in Qt 6.
    qt_gui = SimpleNamespace(QColor=QtGui.QColor, QPainter=QtGui.QPainter,
                             QLinearGradient=QtGui.QLinearGradient, QAction=QtWidgets.QAction)
    bindings = {"PySide6": PySide2, "PySide6.QtWidgets": QtWidgets,
                "PySide6.QtCore": QtCore, "PySide6.QtGui": qt_gui}

    def local_import(name, globals=None, locals=None, fromlist=(), level=0):
        if not level and name in bindings:
            return bindings[name]
        return builtins.__import__(name, globals, locals, fromlist, level)

    spec = importlib.util.spec_from_file_location(
        "_nst_gradient_qt5", Path(__file__).with_name("ColorGradientUi.py"))
    ui = importlib.util.module_from_spec(spec)
    ui.__builtins__ = dict(vars(builtins), __import__=local_import)
    spec.loader.exec_module(ui)
    return ui
