"""ExponBlurSimple regressions for fresh Nuke 15.0v1 and 17.1v2 terminals."""
from pathlib import Path
import tempfile

import nuke


if nuke.GUI or nuke.allNodes() or nuke.NUKE_VERSION_STRING not in ("15.0v1", "17.1v2"):
    raise RuntimeError("Run in a new, empty Nuke 15.0v1 or 17.1v2 terminal session")

TOOLKIT = Path(__file__).resolve().parents[1] / "NukeSurvivalToolkit"
for folder in ("gizmos", "python", "icons", "images", "nk_files"):
    nuke.pluginAddPath(str(TOOLKIT / folder))
FORMAT = nuke.addFormat("64 48 1 NST_expon_simple_probe")


def make_blur(color):
    source = nuke.nodes.Constant()
    source["format"].setValue(FORMAT)
    source["color"].setValue(color)
    blur = nuke.createNode("NST_ExponBlurSimple", inpanel=False)
    blur.setInput(0, source)
    return blur, source


def image_inputs(merge):
    return [merge.input(i) for i in range(merge.inputs()) if i != 2 and merge.input(i)]


def close(actual, expected):
    assert abs(actual - expected) < 1e-6, (actual, expected)


def render_pixels(node, coordinates):
    # Force validation after graph edits and sample a rendered float EXR.
    with tempfile.TemporaryDirectory() as work:
        path = str(Path(work) / "probe.exr")
        writer = nuke.nodes.Write()
        reader = None
        try:
            writer.setInput(0, node)
            writer["file"].setValue(path)
            writer["file_type"].setValue("exr")
            writer["channels"].setValue("rgba")
            writer["datatype"].setValue("32 bit float")
            writer["raw"].setValue(True)
            nuke.execute(writer, 1, 1)
            reader = nuke.nodes.Read()
            reader["file"].fromUserText(path)
            reader["raw"].setValue(True)
            return [reader.sample("rgba." + channel, x, y)
                    for x, y in coordinates for channel in ("red", "green", "blue", "alpha")]
        finally:
            if reader is not None:
                nuke.delete(reader)
            nuke.delete(writer)


def test_average():
    blur, source = make_blur([0.1, 0.2, 0.3, 0.4])
    blur["output2"].setValue("Average")
    blur["AvgMaxOriginal"].setValue(False)
    blur["safeBBox"].setValue(False)
    blur["size"].setValue([0.05, 0.05])
    merge = blur.node("Merge1")
    original = blur.node("Original")
    # Each blur contributes the same constant at the probe, irrespective of size.
    for requested, include in (
        (4, True), (4, False), (1, False), (1, True), (1, False),
        (2, True), (2, False), (5, True), (0, False), (-3, True), (4, True),
    ):
        blur["steps"].setValue(requested)
        blur["includeOriginal"].setValue(include)
        steps = max(1, requested)
        count = steps + int(include)
        assert blur["steps"].value() == steps
        branches = image_inputs(merge)
        assert len(branches) == count
        assert branches.count(original) == int(include)
        assert merge.input(2) is None
        assert blur.node("AverageMult")["whitepoint"].value() == count
        for actual, expected in zip(render_pixels(blur, [(20.5, 20.5)]), source["color"].value()):
            close(actual, expected)


def test_rebuild():
    blur, source = make_blur([0, 0, 0, 1])
    pattern = nuke.nodes.Expression()
    pattern.setInput(0, source)
    pattern["expr0"].setValue("x>15 && x<31 && y>10 && y<28 ? 0.9 : 0.03")
    pattern["expr1"].setValue("x>12 && x<19 && y>15 && y<35 ? 0.7 : 0.02")
    pattern["expr3"].setValue("x>15 && x<31 && y>10 && y<28 ? 0.8 : 0.1")
    blur.setInput(0, pattern)
    samples = [(8.5, 12.5), (18.5, 22.5), (31.5, 17.5), (51.5, 40.5)]
    merge = blur.node("Merge1")
    original = blur.node("Original")
    stock = [node for node in image_inputs(merge) if node != original]
    stock_channels = [node["channels"].value() for node in stock]

    def pixels():
        values = []
        for operation in ("Screen", "Average", "Over"):
            blur["output2"].setValue(operation)
            values.extend(render_pixels(blur, samples))
        return values

    before = pixels()
    assert max(before) > min(before)
    # Growing the bank reuses its stock nodes and preserves their channels.
    blur["steps"].setValue(5)
    assert image_inputs(merge)[:4] == stock
    assert [node["channels"].value() for node in stock] == stock_channels
    assert image_inputs(merge)[4]["channels"].value() == "all"
    # The per-axis radius law is retained across shrink/grow.
    blur["steps"].setValue(4)
    blur["size"].setValue([1, 1.5])
    sizes = [node["size"].value() for node in image_inputs(merge) if node != original]
    for index, components in enumerate(sizes):
        for actual, base in zip(components, sizes[0]):
            close(actual, base * 2 ** index)
    blur["size"].setValue([2, 2])
    blur["steps"].setValue(1)
    blur["includeOriginal"].setValue(False)
    blur["steps"].setValue(4)
    blur["includeOriginal"].setValue(True)
    for actual, expected in zip(pixels(), before):
        close(actual, expected)

    with tempfile.TemporaryDirectory() as work:
        script = str(Path(work) / "blur.nk")
        name = blur.name()
        nuke.scriptSaveAs(script, overwrite=1)
        nuke.scriptClear()
        nuke.scriptOpen(script)
        blur = nuke.toNode(name)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)
        blur["includeOriginal"].setValue(False)
        blur["includeOriginal"].setValue(True)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)


def duplicate_branch(blur):
    with tempfile.TemporaryDirectory() as work, blur:
        path = str(Path(work) / "artist.nk")
        for node in nuke.selectedNodes():
            node.setSelected(False)
        blur.node("Blur2").setSelected(True)
        before = list(blur.nodes())
        nuke.nodeCopy(path)
        for node in nuke.selectedNodes():
            node.setSelected(False)
        nuke.nodePaste(path)
        copy, = [node for node in blur.nodes() if node not in before]
        copy.setInput(0, blur.node("Start"))
        copy["channels"].setValue("rgb")
    return copy


def test_artist_connections():
    blur, _ = make_blur([0.1, 0.2, 0.3, 0.4])
    merge = blur.node("Merge1")
    original = blur.node("Original")
    old_branch = blur.node("Blur4")
    masked_branch = blur.node("Blur3")
    artist_blur = duplicate_branch(blur)
    with blur:
        marker = nuke.nodes.NoOp(name="Artist", xpos=5000)
        consumer = nuke.nodes.NoOp(name="Consumer")
        consumer.setInput(0, old_branch)
        custom = nuke.nodes.Grade()
        custom.setInput(0, blur.node("Start"))
        mask = nuke.nodes.Constant()
        mask["format"].setValue(FORMAT)
        mask["color"].setValue([1, 1, 1, 1])
        merge.setInput(1, custom)
        merge.setInput(2, mask)
        masked_branch.setInput(1, mask)
        masked_branch["channels"].setValue("alpha")
        artist_slot = merge.inputs()
        merge.setInput(artist_slot, artist_blur)

    artist_mask_connected = False

    def verify(steps, include):
        assert blur.node(marker.name()) == marker
        assert consumer.input(0) == old_branch
        assert old_branch.input(0) == blur.node("Start")
        assert merge.input(1) == custom
        assert merge.input(2) == mask
        assert merge.input(3) == masked_branch
        assert masked_branch.input(1) == mask
        assert masked_branch["channels"].value() == "alpha"
        assert merge.input(artist_slot) == artist_blur
        assert artist_blur.input(0) == blur.node("Start")
        assert artist_blur.input(1) == (mask if artist_mask_connected else None)
        assert artist_blur["channels"].value() == "rgb"
        branches = image_inputs(merge)
        assert len(branches) == steps + int(include) + 3
        assert branches.count(original) == int(include)
        assert blur.node("AverageMult")["whitepoint"].value() == len(branches)

    for steps, include in ((1, False), (1, True), (5, True), (2, False), (8, True)):
        blur["steps"].setValue(steps)
        blur["includeOriginal"].setValue(include)
        verify(steps, include)
        if not artist_mask_connected:
            artist_blur.setInput(1, mask)
            artist_mask_connected = True

    with tempfile.TemporaryDirectory() as work:
        script = str(Path(work) / "artist.nk")
        name = blur.fullName()
        names = [node.name() for node in (marker, consumer, old_branch, masked_branch, custom, mask, artist_blur)]
        nuke.scriptSaveAs(script, overwrite=1)
        nuke.scriptClear()
        nuke.scriptOpen(script)
        blur = nuke.toNode(name)
        merge = blur.node("Merge1")
        original = blur.node("Original")
        marker, consumer, old_branch, masked_branch, custom, mask, artist_blur = [blur.node(node) for node in names]
        verify(8, True)
        blur["steps"].setValue(1)
        blur["includeOriginal"].setValue(False)
        verify(1, False)


if __name__ == "__main__":
    for test in (test_average, test_rebuild, test_artist_connections):
        nuke.scriptClear()
        nuke.root()["format"].setValue(FORMAT)
        test()
        print("PASS", nuke.NUKE_VERSION_STRING, test.__name__, flush=True)
    nuke.scriptClear()
