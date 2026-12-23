"""Small synthetic smoke probes. They do not establish full-frame or shot parity."""
import json
import math
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nuke_audit as audit
import nuke


def probe(path):
    nuke.root()["format"].setValue(audit.fmt)
    nuke.root()["last_frame"].setValue(3)
    nodes = audit.create(path)
    if len(nodes) != 1:
        return {"skip": "multi-node"}
    output = nodes[0]
    if path.stem == "NST_MirrorDimension":
        return {"skip": "requires a Card or Axis"}
    if path.stem == "NST_TransformMix":
        output["T1"].setValue(nuke.nodes.Transform(name="startMix").name())
        end = nuke.nodes.Transform(name="endMix")
        end["translate"].setValue([6, 2])
        output["T2"].setValue(end.name())
        output["dissolve"].setValue(0.5)
    source = nuke.nodes.Constant()
    source["color"].setValue([0.35, 0.62, 0.27, 0.85])
    pattern = nuke.nodes.Expression(inputs=[source], expr0="r*x/width",
                                    expr1="g*y/height", expr2="b+frame/20", expr3="a")
    if path.stem in ("NST_DeepBoolean", "NST_DeepFromDepth", "NST_DeepRecolorMatte",
                      "NST_DeepCopyBBox", "NST_DeepHoldoutSmoother", "NST_DeepSer",
                      "NST_DeepKeyMix", "NST_DeepMerge_Advanced", "NST_DeepCropSoft",
                      "NST_DeepSampleCount", "deepThickness"):
        def layer(image, z):
            depth = nuke.nodes.AddChannels(inputs=[image], channels="depth")
            data = nuke.nodes.Expression(inputs=[depth], channel0="depth.Z", expr0=str(z))
            return nuke.nodes.DeepFromImage(inputs=[data])

        deep = layer(pattern, 0.4)
        if path.stem in ("NST_DeepRecolorMatte", "NST_DeepFromDepth"):
            output.setInput(0, pattern)
        else:
            output.setInput(0, deep)
        if path.stem in ("NST_DeepRecolorMatte", "NST_DeepKeyMix", "NST_DeepMerge_Advanced", "NST_DeepBoolean"):
            output.setInput(1, layer(source, 0.7))
        if path.stem in ("NST_DeepCopyBBox", "NST_DeepHoldoutSmoother"):
            output.setInput(1, pattern)
        if path.stem == "NST_DeepKeyMix":
            output.setInput(2, pattern)
        if path.stem == "NST_DeepMerge_Advanced":
            output["output_data"].setValue(1)
        elif path.stem != "NST_DeepSampleCount":
            output = nuke.nodes.DeepToImage(inputs=[output])
    elif output.maxInputs() > 0 and not output.setInput(0, pattern):
        return {"skip": "non-image input"}
    if path.stem == "NST_IIDistort":
        output.setInput(1, pattern)
    channels = [c for c in output.channels() if c.startswith("rgba.")]
    if not channels:
        return {"skip": "no rgba"}
    samples = []
    for frame in (1, 2, 3):
        nuke.frame(frame)
        for x, y in ((13.5, 15.5), (32.5, 24.5)):
            for channel in channels:
                value = output.sample(channel, x, y)
                samples.append(value if math.isfinite(value) else str(value))
    return dict(channels=channels, samples=samples, error=bool(output.hasError()))


if __name__ == "__main__":
    import os
    only = set(os.environ["NST_ONLY"].split())
    with audit.OUT.open("x", encoding="utf-8") as stream:
        for path in audit.inventory():
            if path.stem not in only:
                continue
            print("PROBE", path.name, flush=True)
            try:
                result = probe(path)
            except Exception:
                result = {"exception": traceback.format_exc()}
            result.update(file=path.name, version=nuke.NUKE_VERSION_STRING)
            stream.write(json.dumps(result) + "\n")
            stream.flush()
            print("CLOSE", path.name, flush=True)
            nuke.scriptClear()
