"""Behavioral checks using disposable nodes, synthetic inputs and controlled dialog answers."""
import json
from pathlib import Path
import sys
import tempfile
import traceback
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nuke_audit as audit
import nuke


def make(name):
    for node in nuke.selectedNodes():
        node.setSelected(False)
    return nuke.createNode("NST_" + name, inpanel=False)


def test_id():
    node = make("ID_Extractor")
    node["Red"].setValue("Object")
    node["Blue"].setValue("Object")
    node["extractAll"].execute()
    node["extractAll"].execute()
    outputs = [n for n in node.dependent() if n.Class() == "Shuffle"]
    assert len(outputs) == 2, outputs
    assert {n["alpha"].getValue() for n in outputs} == {1, 3}
    node["Blue"].setValue("Other")
    node["set"].execute()
    assert any(n.name() == "Other" and n["red"].getValue() == 3 for n in outputs)


def test_planar():
    node = make("PlanarProjection")
    camera = nuke.nodes.Camera2()
    camera["translate"].setAnimated(0)
    camera["translate"].setValueAt(0, 1, 0)
    camera["translate"].setValueAt(1, 3, 0)
    node.setInput(0, nuke.nodes.Constant())
    node.setInput(1, camera)
    for i, (x, y) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)], 1):
        knob = node["ip" + str(i)]
        knob.setValue([x, y, -10])
    node["ip1"].setAnimated(0)
    node["ip1"].setValueAt(-1, 1, 0)
    node["ip1"].setValueAt(-2, 3, 0)
    node["identity_frame"].setValue(1)
    node["Calculate"].execute()
    for name in ("op1", "op2", "op3", "op4", "matrix"):
        assert node[name].isAnimated(), name
        assert len(node[name].animation(0).keys()) == 3
    assert node["op2"].valueAt(1) != node["op2"].valueAt(3)


def test_channel():
    node = make("ChannelCreator")
    node["channel1"].setValue("NST test")
    node["generateCopy"].execute()
    assert any(n["to0"].value() == "NST_test.red" for n in nuke.allNodes("Copy"))


def test_stickit():
    import string
    import time
    import NST_compat
    module = NST_compat.stickit()
    assert module.string.split("a  b", " ") == ["a", "", "b"]
    assert module.time.clock() > 0
    assert not hasattr(string, "split") and not hasattr(time, "clock")


def test_vector():
    import NST_VectorTracker as vt
    with patch.object(vt, "J_VTT_Track") as track:
        for text, expected in [("-2--6", (-2, -6)), ("-1-3", (-1, 3)), ("0", (0, 0))]:
            vt.track_range(text)
            track.assert_called_with(*expected)
    node = make("VectorTracker")
    node["add"].execute()
    pos = node["tracker1"]
    pos.setAnimated()
    for frame, x in [(-2, 25), (1000, 36)]:
        pos.setValueAt(x, frame, 0)
    pos.setValueAt(18, 8, 1)
    node["add"].execute()
    node["tracker2"].setValue([42, 12])
    node["add"].execute()
    node["tracker3"].setExpression("frame+10", 0)
    node["export"].execute()
    tracker, = nuke.allNodes("Tracker4")
    tracks = tracker["tracks"]
    assert tracks.getValueAt(-2, 2) == 25 and tracks.getValueAt(1000, 2) == 36
    assert tracks.getValueAt(8, 3) == 18
    assert tracks.getValueAt(3, 64) == 13
    assert tracks.getValueAt(8, 33) == 42 and tracks.getValueAt(8, 34) == 12


def test_cancel():
    node = make("CardToTrack2")
    bg = nuke.nodes.Constant()
    node.setInput(0, bg)
    snapshot = audit.graph()
    with patch.object(nuke, "Panel") as panel:
        panel.return_value.show.return_value = False
        node["C2T"].execute()
        panel.return_value.show.assert_called_once()
    assert node.input(0) == bg and snapshot == audit.graph()


def test_glow():
    node = make("apeGlow")
    with node:
        marker = nuke.nodes.NoOp(name="Artist", xpos=2000)
        merge = nuke.toNode("MergeBlurs")
        mask = nuke.nodes.Constant()
        merge.setInput(2, mask)
    for steps in (4, 1, 8, 10):
        node["s"].setValue(steps)
        assert node.node("Artist") == marker
        assert merge.input(2) == mask
        assert sum(n.Class() == "Blur" for n in node.nodes()) == steps
        # A preserved artist mask or connection can leave gaps between assigned sockets.
        images = [merge.input(i) for i in range(merge.inputs()) if i != 2 and merge.input(i)]
        assert len(images) == steps
        assert all(image.Class() == "Multiply" for image in images)
        blurs = {image.input(0).name() for image in images if image.input(0).Class() == "Blur"}
        assert len(blurs) == steps

    with node:
        custom = nuke.nodes.Grade()
        merge.setInput(1, custom)
    node["s"].setValue(6)
    assert merge.input(1) == custom and merge.input(2) == mask


def rendered_sample(n, channel):
    with tempfile.TemporaryDirectory() as work:
        path = work + "/probe.exr"
        w = nuke.nodes.Write(
            inputs=[n],
            file=path,
            file_type="exr",
            datatype="32 bit float",
            channels="all",
            raw=True,
        )
        nuke.execute(w, 1, 1)
        assert not w.treeHasError()
        source = nuke.nodes.Read(file=path, raw=True)
        value = source.sample(channel, 8.5, 8.5)
        for t in (w, source):
            nuke.delete(t)
        return value


def test_limit():
    node = make("apDespill")
    source = nuke.nodes.Constant()
    source["color"].setValue([0.1, 0.9, 0.1, 1])
    node.setInput(0, source)
    node["imagebased"].setValue(True)
    limit = nuke.nodes.Constant()
    limit["color"].setValue([0.2, 0.3, 0.4, 0.6])
    assert node.setInput(3, limit)
    copy = node.node("CopyLimit")
    for channel, value in (("rgba.alpha", 0.6), ("rgba.red", 0.2)):
        node["limit_channel"].setValue(channel)
        with node:
            assert abs(rendered_sample(copy, "rgba.alpha") - value) < 1e-5, channel


def test_loop():
    node = make("apLoop")
    node["times"].setValue(-2)
    assert node["times"].value() == 0


def test_autocrop():
    node = make("AutoCropTool")
    node.setInput(0, nuke.nodes.Constant())
    with patch.object(nuke, "Panel") as panel:
        panel.return_value.show.return_value = True
        panel.return_value.value.side_effect = {"First Frame": "1", "Last Frame": "3", "Increment": "1"}.__getitem__
        node["go"].execute()
        assert node.node("CurveTool")["autocropdata"].isAnimated()


def test_knobs():
    node = make("X_Aton_Volumetrics")
    node["iterations"].setValue(0)
    assert node["iterations"].value() == 1
    node["diffuse"].setValue(-2)
    assert node["diffuse"].value() == 0
    node = make("ImagePlane3D")
    nuke.frame(3)
    node.node("CornerPin2DLiveMatchmove")["set reference frame"].execute()
    assert node["refFrame"].value() == 3


def test_ocio():
    node = make("DasGrain")
    master = node.node("OCIOColorSpace1")
    incoming = master["in_colorspace"]
    if len(incoming.values()) > 1:
        incoming.setValue(1 if incoming.getValue() != 1 else 0)
    for i in (2, 3, 4):
        follower = node.node("OCIOColorSpace" + str(i))
        for name in ("in_colorspace", "out_colorspace"):
            other = {"in_colorspace": "out_colorspace", "out_colorspace": "in_colorspace"}[name]
            assert follower[name].value() == master[other if i == 4 else name].value()


def expect_cancelled(action):
    try:
        action()
    except RuntimeError as err:
        assert "cancelled" in str(err), err
    else:
        raise AssertionError("Cancellation ignored")


def test_bake_rollback():
    for tool, button, child, name in (
            ("AutoCropTool", "go", "CurveTool", "autocropdata"),
            ("GradMagic", "bakeFrameRange", "CurveToolTopLeft", "intensitydata"),
            ("ImagePlane3D", "bakeFramerange", "Reconcile3DTL", "output")):
        node = make(tool)
        data = node.node(child)[name]
        data.clearAnimated()
        data.setAnimated(0)
        data.setValueAt(2, 1, 0)
        data.setValueAt(5, 3, 0)
        snapshot = data.toScript()
        with patch.object(nuke, "Panel") as panel, patch.object(nuke, "thisNode", return_value=node), \
                patch.object(nuke, "execute", side_effect=RuntimeError("cancelled")) as run:
            panel.return_value.show.return_value = True
            panel.return_value.value.side_effect = {"First Frame": "1", "Last Frame": "3", "Increment": "1"}.__getitem__
            expect_cancelled(lambda: exec(node[button].value(), {"nuke": nuke}))
            run.assert_called_once()
        assert data.toScript() == snapshot, (tool, data.toScript(), snapshot)


def camera_inputs(tool):
    node = make(tool)
    camera = nuke.nodes.Camera2()
    camera["translate"].setValue([0, 0, 10])
    node.setInput(0, nuke.nodes.Constant())
    node.setInput(1, camera)
    return node


def test_card_cancel():
    import NST_cardToTrack as cards
    node = camera_inputs("CardToTrack")
    image = nuke.nodes.Constant()
    card = nuke.nodes.Card2(inputs=[image])
    node.setInput(2, card)
    node.node("NoOp2")["extraStuff"].setValue(3)
    assert node["extraHelper"].value() == 3
    nuke.nodes.NoOp(name="r1")
    snapshot = audit.graph()
    switch = node.node("Switch")["which"]
    previous = switch.toScript()
    with patch.object(nuke, "Panel") as panel, patch.object(nuke, "thisNode", return_value=node), \
            patch.object(nuke, "execute", side_effect=RuntimeError("cancelled")) as run:
        panel.return_value.show.return_value = True
        panel.return_value.value.side_effect = {"label:": "trial", "firstFrame:": "1", "lastFrame:": "3",
                                              "ref frame:": "1"}.__getitem__
        expect_cancelled(cards.go)
        run.assert_called_once()
        assert switch.toScript() == previous
        assert audit.graph() == snapshot and card.input(0) == image and node.input(2) == card


def test_card_output():
    import NST_cardToTrack as cards
    node = camera_inputs("CardToTrack")
    node["CornerPin"].setValue(True)
    node["Card_1"].setValue(False)
    node["Transform"].setValue(False)
    node["Matrix"].setValue(False)
    node["Roto"].setValue(False)
    node.input(1)["translate"].setExpression("frame*0.1", 0)
    before = set(nuke.allNodes())
    with patch.object(nuke, "Panel") as panel, patch.object(nuke, "thisNode", return_value=node), \
            patch.object(nuke, "ask", return_value=False):
        panel.return_value.show.return_value = True
        panel.return_value.value.side_effect = {"label:": "trial", "firstFrame:": "1", "lastFrame:": "3",
                                              "ref frame:": "1"}.__getitem__
        cards.go()
    pin, = set(nuke.allNodes()) - before
    assert pin["to1"].valueAt(1) != pin["to1"].valueAt(3)


def test_projection_cancel():
    import NST_cardToTrack_v9 as cards
    node = camera_inputs("CardToTrack2")
    before = set(node.knobs())
    snapshot = audit.graph()
    values = {"label:": "trial", "firstFrame:": "1", "lastFrame:": "3", "ref frame:": "1"}
    with patch.object(nuke, "Panel") as panel, patch.object(nuke, "thisNode", return_value=node), \
            patch.object(nuke, "ProgressTask") as progress, patch.object(nuke, "ask", return_value=False):
        panel.return_value.show.return_value = True
        panel.return_value.value.side_effect = values.__getitem__
        progress.return_value.isCancelled.return_value = True
        expect_cancelled(cards.go)
        assert before == set(node.knobs())
        assert snapshot == audit.graph()
        progress.return_value.isCancelled.return_value = False
        cards.go()
        assert "to1_X_trial" in node.knobs()
        node["to1_X_trial"].setExpression("10+frame", 0)
        previous = {k: knob.toScript() for k, knob in node.knobs().items() if k.endswith("_X_trial")}
        values["lastFrame:"] = "9"
        progress.return_value.isCancelled.side_effect = [False] * 11 + [True]
        expect_cancelled(cards.go)
        for key, script in previous.items():
            assert node[key].toScript() == script, key
        assert snapshot == audit.graph()

    for name in ("TranslateT_X_trial", "matrix_X_trial"):
        node[name].setAnimated(0)
        node[name].setValueAt(5, 1, 0)
    node.input(1)["translate"].setValue([1, 0, 10])
    previous = {k: knob.toScript() for k, knob in node.knobs().items() if k.endswith("_X_trial")}
    for stage in ("Calculating Translate", "Calculating Matrix"):
        def task_for(name):
            item = MagicMock()
            item.isCancelled.return_value = name == stage
            return item

        with patch.object(nuke, "thisNode", return_value=node), \
                patch.object(nuke, "ProgressTask", side_effect=task_for):
            expect_cancelled(cards.recalculate_camera)
        for key, script in previous.items():
            assert node[key].toScript() == script, (stage, key)

    # Mixed selections must update only this group's exported nodes.
    card = nuke.nodes.Card2()
    foreign = nuke.nodes.Card2()
    for output, owner in ((card, node.name()), (foreign, "Other")):
        tag = nuke.Text_Knob("card_to_track", "")
        output.addKnob(tag)
        tag.setValue(owner + ":card: trial")
        output.setSelected(True)
    node["Translate_X_trial"].clearAnimated()
    node["Translate_X_trial"].setValue([1, 2, 3])
    node.setSelected(True)
    node["updateBaked"].execute()
    assert card["translate"].value() == [1, 2, 3]
    assert foreign["translate"].value() == [0, 0, 0]
    node["selectBaked"].execute()
    assert nuke.selectedNodes() == [card]
    card["card_to_track"].setValue(node.name() + ":card: removed")
    with patch.object(nuke, "message") as alert:
        node["updateBaked"].execute()
        alert.assert_called_once()


def test_deep_count():
    node = make("DeepSampleCount")
    source = nuke.nodes.Constant()
    source["color"].setValue([0.3, 0.6, 0.2, 0.85])
    deep = nuke.nodes.DeepFromImage(inputs=[source])
    node.setInput(0, deep)
    with node:
        marker = nuke.nodes.Expression(name="Custom")
    for count in (5, 48, 20):
        node.node("menu1")["max_count"].setValue(str(count))
        assert node.node("Custom") == marker
        last = node.node("end_count").input(0)
        assert last["id"].value() == count, (count, last.name(), last["id"].value())
        assert abs(last["sum"].value() - (1 - 0.9 ** count)) < 1e-6
        assert "deepSample.count" in node.channels()
        assert rendered_sample(node, "deepSample.count") == 1
        assert abs(rendered_sample(node, "rgba.red") - 127 / 255) < 1e-6



if __name__ == "__main__":
    with audit.OUT.open("x", encoding="utf-8") as stream:
        for name, test in list(globals().items()):
            if not name.startswith("test_"):
                continue
            nuke.scriptClear()
            nuke.root()["format"].setValue(audit.fmt)
            nuke.root()["last_frame"].setValue(3)
            print("ACTION", name, flush=True)
            result = {"test": name, "version": nuke.NUKE_VERSION_STRING}
            try:
                test()
            except Exception:
                result["error"] = traceback.format_exc()
            stream.write(json.dumps(result) + "\n")
            stream.flush()
        nuke.scriptClear()
