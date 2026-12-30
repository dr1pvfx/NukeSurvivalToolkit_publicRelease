"""Focused native checks in disposable Nuke 15.0v1 and 17.1v2 sessions."""
from pathlib import Path
import tempfile

import nuke


if nuke.GUI or nuke.allNodes() or nuke.NUKE_VERSION_STRING not in ("15.0v1", "17.1v2"):
    raise RuntimeError("Run in a new, empty Nuke 15.0v1 or 17.1v2 terminal session")

TOOLKIT = Path(__file__).resolve().parents[1] / "NukeSurvivalToolkit"
for folder in ("gizmos", "python", "icons", "images", "nk_files"):
    nuke.pluginAddPath(str(TOOLKIT / folder))
FORMAT = nuke.addFormat("64 48 1 NST_dual_probe")


def make_glow(color):
    source = nuke.nodes.Constant()
    source["format"].setValue(FORMAT)
    source["color"].setValue(color)
    glow = nuke.createNode("NST_ExponGlow", inpanel=False)
    glow.setInput(0, source)
    return glow, source


def image_inputs(merge):
    return [merge.input(i) for i in range(merge.inputs()) if i != 2 and merge.input(i)]


def close(actual, expected):
    assert abs(actual - expected) < 1e-6, (actual, expected)


def render_pixels(node, coordinates):
    # Rendering forces request/validation in both versions after graph edits.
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


def test_keymix_bounds():
    def crop(color, box):
        source = nuke.nodes.Constant()
        source["format"].setValue(FORMAT)
        source["color"].setValue(color)
        cropped = nuke.nodes.Crop(inputs=[source])
        cropped["box"].setValue(box)
        return cropped

    def bounds(node):
        box = node.bbox()
        return box.x(), box.y(), box.x() + box.w(), box.y() + box.h()

    b = crop([0.125, 0.25, 0.5, 0.75], [4, 6, 32, 38])
    a = crop([1, 0, 0, 1], [16, 8, 58, 42])
    mask = crop([0.65, 1, 1, 0.25], [22, 4, 42, 34])
    native = nuke.nodes.Keymix(inputs=[b, a, mask], channels="rgba")
    key = nuke.createNode("NST_KeymixBBox", inpanel=False)
    for i, source in enumerate((b, a, mask)):
        key.setInput(i, source)
    points = [(12.5, 15.5), (26.5, 25.5), (50.5, 28.5)]
    # An ordinary mask can limit A. Outside it, an inverted mask needs all of A.
    limited = bounds(key)
    assert limited[2] == bounds(mask)[2] < bounds(a)[2]
    for inverted, channel, matte in ((True, "alpha", mask), (True, "red", mask),
                                     (False, "none", mask), (False, "alpha", None)):
        for node in (key, native):
            node.setInput(2, matte)
            node["maskChannel"].setValue(channel)
            node["invertMask"].setValue(inverted)
        for mode in ("A", "B", "union"):
            for node in (key, native):
                node["bbox"].setValue(mode)
            assert bounds(key) == bounds(native), (inverted, channel, mode)
        assert render_pixels(key, points) == render_pixels(native, points)

    key.setInput(2, mask)
    assert bounds(key) == limited
    # A and the mask no longer overlap. An empty intersection must not add
    # a one-pixel strip to B or discard channels contributed by A.
    key.setInput(1, crop([1, 0, 0, 1], [48, 8, 58, 42]))
    assert bounds(key) == bounds(b)
    assert render_pixels(key, points) == render_pixels(b, points)
    key.setInput(0, nuke.nodes.Remove(inputs=[b], operation="keep", channels="alpha"))
    assert bounds(key) == bounds(b)
    assert set(key.channels()) == set(b.channels())


def test_expon_glow_average():
    glow, source = make_glow([0.1, 0.2, 0.3, 0.4])
    glow["tolerance_2"].setValue(False)
    glow["effectOnly"].setValue(True)
    glow["output2"].setValue("Average")
    glow["safeBBox"].setValue(False)
    # Tiny nonzero blur preserves the constant at the probe point.
    glow["size"].setValue([0.05, 0.05])
    glow["falloffType"].setValue("Linear")
    merge = glow.node("Merge1")
    average = glow.node("AverageMult")
    original = glow.node("Original")
    for requested, include in (
        (10, False), (1, False), (1, True), (1, False),
        (2, True), (4, True), (4, False), (0, False),
        (-3, True), (3, True), (10, False),
    ):
        glow["steps"].setValue(requested)
        glow["includeOriginal"].setValue(include)
        steps = max(1, requested)
        count = steps + int(include)
        assert glow["steps"].value() == steps
        branches = image_inputs(merge)
        assert len(branches) == count
        assert branches.count(original) == int(include)
        assert merge.input(2) is None
        assert average["whitepoint"].value() == count
        for actual, component in zip(render_pixels(glow, [(20.5, 20.5)]), source["color"].value()):
            # The linear falloff weights are 1, (steps-1)/steps, ..., 1/steps.
            expected = component * ((steps + 1) / 2 + int(include)) / count
            close(actual, expected / steps)


def test_expon_glow_rebuild():
    glow, source = make_glow([0, 0, 0, 1])
    pattern = nuke.nodes.Expression()
    pattern.setInput(0, source)
    pattern["expr0"].setValue("x>15 && x<31 && y>10 && y<28 ? 2 : 0.03")
    pattern["expr1"].setValue("x>12 && x<19 && y>15 && y<35 ? 1.5 : 0.02")
    glow.setInput(0, pattern)
    samples = [(8.5, 12.5), (18.5, 22.5), (31.5, 17.5), (51.5, 40.5)]

    def pixels():
        return render_pixels(glow, samples)

    # Rebuilding back to the shipped ten steps must preserve the original look.
    before = pixels()
    glow["steps"].setValue(1)
    glow["includeOriginal"].setValue(True)
    glow["steps"].setValue(10)
    glow["includeOriginal"].setValue(False)
    for actual, expected in zip(pixels(), before):
        close(actual, expected)

    # Real script serialization preserves the callback and its dynamic graph.
    with tempfile.TemporaryDirectory() as work:
        script = str(Path(work) / "glow.nk")
        name = glow.name()
        nuke.scriptSaveAs(script, overwrite=1)
        nuke.scriptClear()
        nuke.scriptOpen(script)
        glow = nuke.toNode(name)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)
        glow["includeOriginal"].setValue(True)
        glow["includeOriginal"].setValue(False)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)


def duplicate_branch(glow):
    with tempfile.TemporaryDirectory() as work, glow:
        path = str(Path(work) / "artist.nk")
        for node in nuke.selectedNodes():
            node.setSelected(False)
        glow.node("Blur2").setSelected(True)
        glow.node("Multiply2").setSelected(True)
        before = list(glow.nodes())
        nuke.nodeCopy(path)
        for node in nuke.selectedNodes():
            node.setSelected(False)
        nuke.nodePaste(path)
        copies = [node for node in glow.nodes() if node not in before]
        artist_blur, = [node for node in copies if node.Class() == "Blur"]
        artist_mult, = [node for node in copies if node.Class() == "Multiply"]
        artist_blur.setInput(0, glow.node("Start"))
        artist_mult.setInput(0, artist_blur)
        artist_blur["channels"].setValue("rgb")
        artist_mult["channels"].setValue("alpha")
    return artist_blur, artist_mult


def check_artist_connections(glow):
    merge = glow.node("Merge1")
    original = glow.node("Original")
    old_branch = image_inputs(merge)[-1]
    artist_blur, artist_mult = duplicate_branch(glow)
    with glow:
        marker = nuke.nodes.NoOp(name="Artist", xpos=5000)
        consumer = nuke.nodes.NoOp(name="Consumer")
        consumer.setInput(0, old_branch)
        custom = nuke.nodes.Grade()
        custom.setInput(0, glow.node("Start"))
        mask = nuke.nodes.Constant()
        mask["format"].setValue(FORMAT)
        mask["color"].setValue([1, 1, 1, 1])
        merge.setInput(1, custom)
        merge.setInput(2, mask)
        artist_slot = merge.inputs()
        merge.setInput(artist_slot, artist_mult)

    artist_mask_connected = False

    def verify(steps, include):
        assert glow.node(marker.name()) == marker
        assert consumer.input(0) == old_branch
        assert merge.input(1) == custom
        assert merge.input(2) == mask
        assert merge.input(artist_slot) == artist_mult
        assert artist_mult.input(0) == artist_blur
        assert artist_mult.input(1) == (mask if artist_mask_connected else None)
        assert artist_blur.input(0) == glow.node("Start")
        assert artist_blur["channels"].value() == "rgb"
        assert artist_mult["channels"].value() == "alpha"
        branches = image_inputs(merge)
        assert len(branches) == steps + int(include) + 2
        assert branches.count(original) == int(include)
        assert glow.node("AverageMult")["whitepoint"].value() == len(branches)

    for steps, include in ((1, False), (1, True), (5, True), (2, False), (8, True)):
        glow["steps"].setValue(steps)
        glow["includeOriginal"].setValue(include)
        verify(steps, include)
        # The first reduction protects the unmasked duplicate. Then also check
        # an artist mask connection during subsequent edits and after reopening.
        if not artist_mask_connected:
            artist_mult.setInput(1, mask)
            artist_mask_connected = True

    # Serialized ownership must distinguish copies from newly generated pairs.
    with tempfile.TemporaryDirectory() as work:
        script = str(Path(work) / "artist.nk")
        group_name = glow.fullName()
        names = [node.name() for node in (marker, consumer, old_branch, custom, mask, artist_blur, artist_mult)]
        nuke.scriptSaveAs(script, overwrite=1)
        nuke.scriptClear()
        nuke.scriptOpen(script)
        glow = nuke.toNode(group_name)
        merge = glow.node("Merge1")
        original = glow.node("Original")
        marker, consumer, old_branch, custom, mask, artist_blur, artist_mult = [glow.node(name) for name in names]
        verify(8, True)
        glow["steps"].setValue(1)
        glow["includeOriginal"].setValue(False)
        verify(1, False)
    return glow


def test_expon_glow_artist_connections():
    glow, source = make_glow([0.1, 0.2, 0.3, 0.4])
    check_artist_connections(glow)


def make_lightwrap():
    fg_constant = nuke.nodes.Constant()
    fg_constant["format"].setValue(FORMAT)
    fg_constant["color"].setValue([0.2, 0.3, 0.4, 1])
    foreground = nuke.nodes.Expression()
    foreground.setInput(0, fg_constant)
    foreground["expr0"].setValue("x<32 ? r : 0")
    foreground["expr1"].setValue("x<32 ? g : 0")
    foreground["expr2"].setValue("x<32 ? b : 0")
    foreground["expr3"].setValue("x<32 ? 1 : 0")
    bg_constant = nuke.nodes.Constant()
    bg_constant["format"].setValue(FORMAT)
    bg_constant["color"].setValue([1.5, 2, 3, 1])
    background = nuke.nodes.Expression()
    background.setInput(0, bg_constant)
    background["expr0"].setValue("x>=30 && x<40 ? 4 : r")
    background["expr1"].setValue("y>12 && y<26 ? 5 : g")
    wrap = nuke.createNode("NST_LightWrapPro", inpanel=False)
    wrap.setInput(0, foreground)
    wrap.setInput(1, background)
    return wrap


def blur_sizes(glow):
    return [component for mult in image_inputs(glow.node("Merge1"))
            for component in mult.input(0)["size"].value()]


def test_lightwrap_rebuild():
    wrap = make_lightwrap()
    names = ("ExponGlowWrapHighlight", "ExponGlowWrapAll")
    controls = ("steps", "steps_1")
    groups = [wrap.node(name) for name in names]
    assert [group["steps"].value() for group in groups] == [6, 8]
    assert [group["size"].value(0) for group in groups] == [4, 10]
    assert [group["falloffType"].value() for group in groups] == ["smooth1", "pLinear"]
    sizes = [blur_sizes(group) for group in groups]

    def pixels():
        values = []
        for view in ("Final Output", "Highlight Wrap", "OverAll Wrap", "Effect Only"):
            wrap["outputView"].setValue(view)
            values.extend(render_pixels(wrap, [(28.5, 12.5), (30.5, 20.5), (31.5, 22.5), (33.5, 15.5)]))
        return values

    before = pixels()
    for offset in (16, 32):
        assert any(before[offset + index] != 0 for index in range(16) if index % 4 != 3)
    for group, control, steps, initial_sizes in zip(groups, controls, (6, 8), sizes):
        # The outer controls must continue to reach both child callbacks.
        wrap[control].setValue(1)
        assert group["steps"].value() == 1
        assert len(image_inputs(group.node("Merge1"))) == 1
        group["includeOriginal"].setValue(True)
        assert group.node("Merge1").input(1) == group.node("Original")
        assert group.node("AverageMult")["whitepoint"].value() == 2
        wrap[control].setValue(steps)
        group["includeOriginal"].setValue(False)
        assert len(image_inputs(group.node("Merge1"))) == steps
        for actual, expected in zip(blur_sizes(group), initial_sizes):
            close(actual, expected)

    for actual, expected in zip(pixels(), before):
        close(actual, expected)
    with tempfile.TemporaryDirectory() as work:
        script = str(Path(work) / "wrap.nk")
        name = wrap.name()
        nuke.scriptSaveAs(script, overwrite=1)
        nuke.scriptClear()
        nuke.scriptOpen(script)
        wrap = nuke.toNode(name)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)
        for name, control, steps in zip(names, controls, (6, 8)):
            wrap[control].setValue(0)
            group = wrap.node(name)
            assert group["steps"].value() == 1
            assert len(image_inputs(group.node("Merge1"))) == 1
            wrap[control].setValue(steps)
        for actual, expected in zip(pixels(), before):
            close(actual, expected)


def test_lightwrap_average():
    wrap = make_lightwrap()
    with wrap:
        constant = nuke.nodes.Constant()
        constant["format"].setValue(FORMAT)
        constant["color"].setValue([0.1, 0.2, 0.3, 0.4])
    for name in ("ExponGlowWrapHighlight", "ExponGlowWrapAll"):
        glow = wrap.node(name)
        glow.setInput(0, constant)
        glow.setInput(1, None)
        wrap.node("Output1").setInput(0, glow)
        glow["output2"].setValue("Average")
        glow["AvgMaxOriginal"].setValue(False)
        glow["falloffType"].setValue("Linear")
        glow["size"].setValue([0.05, 0.05])
        for requested, include in ((1, False), (1, True), (1, False), (2, True), (5, False), (-3, True)):
            glow["steps"].setValue(requested)
            glow["includeOriginal"].setValue(include)
            steps = max(1, requested)
            count = steps + int(include)
            assert glow["steps"].value() == steps
            assert len(image_inputs(glow.node("Merge1"))) == count
            assert glow.node("AverageMult")["whitepoint"].value() == count
            for actual, component in zip(render_pixels(wrap, [(20.5, 20.5)]), constant["color"].value()):
                expected = component * ((steps + 1) / 2 + int(include)) / count
                close(actual, expected)


def test_lightwrap_artist_connections():
    wrap = make_lightwrap()
    for name in ("ExponGlowWrapHighlight", "ExponGlowWrapAll"):
        root_name = wrap.name()
        check_artist_connections(wrap.node(name))
        wrap = nuke.toNode(root_name)


if __name__ == "__main__":
    for test in (test_keymix_bounds, test_expon_glow_average, test_expon_glow_rebuild, test_expon_glow_artist_connections,
                 test_lightwrap_rebuild, test_lightwrap_average, test_lightwrap_artist_connections):
        nuke.scriptClear()
        nuke.root()["format"].setValue(FORMAT)
        test()
        print("PASS", nuke.NUKE_VERSION_STRING, test.__name__, flush=True)
    nuke.scriptClear()
