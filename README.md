# Nuke Survival Toolkit for Nuke 15.0v1 and 17.1v2

An independent, AI-assisted refactor of [Tony Lyons’ Nuke Survival Toolkit](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease). Every shipped gizmo and script went through a compatibility review and a Nuke 17.1v2 load, save and reopen test. This fork fixes legacy callbacks, protects artist work during interrupted bakes and reduces repeated calculations. It keeps the original tool names and menu layout.

**[Download the fork](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/archive/refs/heads/dev.zip)** · [Original 357-tool audit](docs/TOOLS.md) · [Test instructions and limitations](docs/TESTING.md) · [Current changes](CHANGELOG.md#unreleased)

## What changed

- [DasGrain 3](https://github.com/dr1pvfx/DasGrain) adds sampled RGB analysis and Blink patch scatter. The Group works without a native library. Existing comps keep their embedded version.
- KeymixBBox keeps the full foreground available to inverted masks. For a normal mask that misses the foreground, union keeps the background bounds.
- Erode_Fine tracks animated direction changes. GuidedBlur handles nearly flat guides. Several glows and light wraps offer faster Gaussian sampling that can change fine highlight detail.
- CardToTrack preserves connected footage and Cards. Interrupted bakes restore earlier curves in CardToTrack2, AutoCropTool, GradMagic and ImagePlane3D.
- VectorTracker exports sparse keys and expression-driven positions to Tracker4. PlanarProjection and ChannelCreator use Python 3 syntax.
- DeepSampleCount evaluates the preceding sum once per level and leaves unrelated Expression nodes alone. The gradient editor avoids rewriting curves when opening the panel or selecting a stop.
- Gizmos and Python helpers load in terminal Nuke. Several callbacks now skip unrelated knob changes or a node that Nuke has already detached.

The fork changes 71 gizmos and six scripts, plus shared Python and startup code. The other 280 tool files remain identical to [upstream 2.2.0 at b6ebfa3](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease/tree/b6ebfa3e88fb8cd00d02bd3f5e74b83da2978d9e). Original authors retain credit in their tools. See the [license](LICENSE) and individual source notices.

## What was tested

On Apple silicon, both Nuke versions passed the load, save and reopen checks for all 292 gizmos and 65 scripts. Each run also checked 17 native actions and sampled 213 tools with synthetic inputs. The [test guide](docs/TESTING.md#dual-version-filter-regressions) covers focused render comparisons for masks, glows and light wraps.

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
