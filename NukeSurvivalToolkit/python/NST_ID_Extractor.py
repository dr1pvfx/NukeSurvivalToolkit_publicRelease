"""ID Extractor. Keep the public callbacks used by existing groups."""
import nuke
import nukescripts


# Channel name, Shuffle selector, relative x, tile color
CHANNELS = (("Red", 1, -100, 2466250752),
            ("Green", 2, 0, 1063467008),
            ("Blue", 3, 100, 1027575296))


def _matte(node):
    if node.Class() == "Shuffle":
        selectors = {node[k].getValue() for k in ("red", "green", "blue", "alpha")}
        if len(selectors) == 1:
            return selectors.pop()
    return None


def set():
    source = nuke.thisNode()
    names = {m: source[k].value() for k, m, _, _ in CHANNELS}
    for shuffle in source.dependent():
        if shuffle.input(0) != source:
            continue
        name = names.get(_matte(shuffle))
        if not name:
            continue
        shuffle.setName(name.replace(" ", "_"))
        for anchor in shuffle.dependent():
            if anchor.Class() == "NoOp" and anchor.input(0) == shuffle and "title" in anchor.knobs():
                anchor["title"].setValue(name)


def _extract(channels):
    source = nuke.thisNode()
    parent = source.fullName().rpartition(".")[0]
    with (nuke.toNode("root." + parent) if parent else nuke.root()):
        existing = {_matte(n) for n in source.dependent() if n.input(0) == source}
        try:
            for channel, selector, offset, color in channels:
                name = source[channel].value()
                if not name or selector in existing:
                    continue
                shuffle = nuke.nodes.Shuffle(name=name.replace(" ", "_"))
                shuffle.setXYpos(source.xpos() + offset, source.ypos() + 110)
                shuffle.autoplace()
                shuffle.setInput(0, source)
                shuffle["tile_color"].setValue(color)
                for key in ("red", "green", "blue", "alpha"):
                    shuffle[key].setValue(selector)
                shuffle["note_font_size"].setValue(12)
                shuffle["note_font_color"].setValue(4294967040)
                try:
                    import stamps
                except ModuleNotFoundError as exc:
                    if exc.name != "stamps":
                        raise
                else:
                    nukescripts.clear_selection_recursive()
                    shuffle.setSelected(True)
                    stamps.anchor(title=name, tags="ID", input_node="", node_type="2D")
        finally:
            nukescripts.clear_selection_recursive()
            source.setSelected(True)


def extractRed():
    _extract(CHANNELS[:1])


def extractGreen():
    _extract(CHANNELS[1:2])


def extractBlue():
    _extract(CHANNELS[2:])


def extractAll():
    _extract(CHANNELS)


def reset():
    source = nuke.thisNode()
    for channel, *_ in CHANNELS:
        source[channel].setValue("")
