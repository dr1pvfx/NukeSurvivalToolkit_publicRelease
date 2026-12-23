# Nuke Survival Toolkit for Nuke 17.1v2

An independent, AI-assisted refactor of [Tony Lyons’ Nuke Survival Toolkit](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease). Every shipped gizmo and script went through a compatibility review and a Nuke 17.1v2 load, save and reopen test. This fork fixes legacy callbacks, protects artist work during interrupted bakes and reduces repeated calculations. It keeps the original tool names and menu layout.

**[Download the fork](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/archive/refs/heads/dev.zip)** · [Changelog for all 357 tools](docs/TOOLS.md) · [Test instructions and limitations](docs/TESTING.md) · [Release history](CHANGELOG.md)

## What changed

- CardToTrack preserves connected footage and Cards. Interrupted bakes restore earlier curves in CardToTrack2, AutoCropTool, GradMagic and ImagePlane3D.
- VectorTracker exports sparse keys and expression-driven positions to Tracker4. PlanarProjection and ChannelCreator use Python 3 syntax.
- DeepSampleCount evaluates the preceding sum once per level and leaves unrelated Expression nodes alone. The gradient editor avoids rewriting curves when opening the panel or selecting a stop.
- Gizmos and Python helpers load in terminal Nuke. Several callbacks now skip unrelated knob changes or a node that Nuke has already detached.

The fork changes 42 gizmos and four scripts, plus shared Python and startup code. The other 311 tool files remain identical to [upstream 2.2.0 at b6ebfa3](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease/tree/b6ebfa3e88fb8cd00d02bd3f5e74b83da2978d9e). Original authors retain credit in their tools. See the [license](LICENSE) and individual source notices.

## What was tested

| Check | Result on macOS, Apple silicon, Nuke 17.1v2 |
| --- | --- |
| Create or paste, save and reopen | 292 gizmos and 65 scripts passed |
| Graph structure | 22,453 node instances inspected, including nested groups. All 356 tools that opened upstream retained their graph structure |
| Embedded Python | 2,337 callback and button scripts compiled |
| Sampled output | 5,034 values matched exactly across 211 deterministic tools. Two additional random generators varied between runs |
| Focused behavior | 17 native checks, plus toolbar registration tests and an offscreen Qt check |

These tests cover graph integrity and selected behaviors. They do not establish full-frame parity, GPU compatibility, every GUI interaction or performance on production shots. **UVEditor_demo_clean** opens but needs the external geometry file `Trex_UVtile_skin.abc`. The optional Swap command uses `csnuke_tools`. Stamps integration requires `stamps`. Check the [individual results](docs/TOOLS.md) before adopting a tool.

## Install

1. Unzip the [download](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/archive/refs/heads/dev.zip). Keep the inner `NukeSurvivalToolkit` folder intact.
2. In your user `.nuke/init.py`, point Nuke at that folder. Replace any previous NST path so only one copy loads.

   ```python
   import nuke
   nuke.pluginAddPath("/absolute/path/to/NukeSurvivalToolkit")
   ```

3. Restart Nuke. Open the **NukeSurvivalToolkit** toolbar. The optional **Expression Nodes** menu can be enabled with `LOAD_EXPRESSION_MENU = True` in the toolkit’s `menu.py`.

To roll back, restore your previous path and restart Nuke. Existing pasted groups may carry embedded callbacks from the version used to create them. Test on a copy of your comp before replacing any groups.

## Documentation and credits

The original [installation video](https://youtu.be/MQq9GH3SekA) and [tool wiki](https://creativelyons.github.io/NukeSurvivalToolkit_Wiki/) describe the upstream tools. For offline help, unpack the [wiki documentation release](https://github.com/CreativeLyons/NukeSurvivalToolkit_Wiki/releases/) so `NukeSurvivalToolkit/NST_Documentation/index.html` exists. Open **NukeSurvivalToolkit → Documentation** in Nuke.

Thanks to Tony Lyons and all contributing tool authors. This fork is maintained independently. See the [development guide](DEVELOPMENT.md) for the plugin layout.
