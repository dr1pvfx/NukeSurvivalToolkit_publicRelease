"""Make NST nodes and callback modules available to GUI and terminal Nuke."""
from pathlib import Path
import nuke

for _folder in ("gizmos", "python", "icons", "images", "nk_files"):
    nuke.pluginAddPath((Path(__file__).resolve().parent / _folder).as_posix())
