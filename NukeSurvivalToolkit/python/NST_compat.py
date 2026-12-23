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
    import ColorGradientUi as ui
    from PySide6.QtCore import QSignalBlocker
    from PySide6.QtGui import QColor

    class Editor(ui.Example):
        def updateSlider(self, color):
            for slider, value in ((self.hue, color.hsvHueF()),
                                  (self.sat, color.hsvSaturationF()),
                                  (self.lum, color.valueF())):
                with QSignalBlocker(slider):
                    slider.setValue(round(max(0, value) * 255))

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
