# Nuke Survival Toolkit for Nuke 15 and 17

An independent, AI-assisted refactor of [Tony Lyons’ Nuke Survival Toolkit](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease), tested with **Nuke 15.0v1 and 17.1v2**. The toolkit includes 357 compositing tools, presets and demo scripts. This fork updates grain restoration, masks, glows, filtering, tracking and legacy callbacks while retaining the original tool names and menu layout.

**[Download the fork](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/archive/refs/heads/dev.zip)** · [Install](#install) · [What's new](#whats-new) · [All changed tools](#changes-by-tool) · [Test guide](docs/TESTING.md)

## What's new

- **[DasGrain 3](#using-dasgrain-3)** adds sampled RGB analysis, Blink patch scatter and a choice of mask blends. The RGB curves remain editable. If you cancel Analyze or Nuke reports a read error, DasGrain keeps the previous curves.
- **KeymixBBox handles inverted masks.** It keeps the full foreground available to an inverted mask and preserves the background bounds in union mode when a normal mask misses the foreground entirely.
- **More reliable matte and filter processing.** Erode_Fine follows animated size changes, GuidedBlur handles nearly flat guides, ColorSmear and FractalBlur restrict matte work to alpha, and RadialDilate reduces repeated elliptical sampling calculations.
- **Optional Fast Gaussian sampling.** Six glow and wrap tools now offer a switch for coarser Gaussian sampling at selected radii. It is off by default. Fine details and bright edges can differ when enabled.
- **Safer tracking, projection and blur rebuilds.** CardToTrack preserves artist inputs, interrupted bakes restore earlier curves, VectorTracker exports to Tracker4, and rebuilding exponential blur banks preserves unrelated nodes, masks and connections.
- **Modern Nuke compatibility.** The toolkit loads in terminal Nuke, the gradient editor supports both Qt bindings, and Python 3 and BlinkScript fixes cover legacy tools, including cleanup callbacks.

## Install

1. Unzip the [download](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/archive/refs/heads/dev.zip). Keep the inner `NukeSurvivalToolkit` folder intact.
2. Add the folder to your user `.nuke/init.py`. Replace any previous NST path so only one copy loads.

   ```python
   import nuke
   nuke.pluginAddPath("/absolute/path/to/NukeSurvivalToolkit")
   ```

3. Restart Nuke and open the **NukeSurvivalToolkit** toolbar, or find tools with the Tab search. The optional **Expression Nodes** menu can be enabled by setting `LOAD_EXPRESSION_MENU = True` in the toolkit's `menu.py`.

**Upgrading an existing comp?** Saved Groups keep the graph and callbacks they had when you created them. On a copy of your comp, create a fresh node and compare the results before transferring settings. To roll back the installation, restore the previous plugin path and restart Nuke.

### Using DasGrain 3

1. Connect **0** to the comp, **1** to the original plate and **2** to the degrained plate. Inputs **3** and **4** accept a mask and external normalized grain. Set the project color space and the camera’s native linear space.
2. Start with **Balanced → Rising → Analyze**. Inspect the RGB curves on **Adjust**. **Quick** uses fewer samples. For small masks or sparse exposure ranges, try **Detailed** or include more frames. **Measured** retains dips such as highlight roll-off. **Classic** scans whole frames for each brightness bin.
3. For grain replacement, enable **Scatter** on **Replace** and select a clean patch of grain without picture detail. **Patch blend** is the default scatter pattern. It keeps RGB samples together, rotates patch boundaries and blends overlaps. **Fast Voronoi** and **Classic Voronoi** are also available. Use the grain QC output to inspect seams and turn off the pattern overlay before rendering.
4. With a replacement mask, **Equal power** blends independent zero-mean grain while preserving its strength. **Linear** is useful for correlated grain or shared offsets. **Classic** provides the previous mask gain approximation.

The [toolkit Group](NukeSurvivalToolkit/gizmos/NST_DasGrain.gizmo) builds on Fabian Holtz’s DasGrain 1.8. Its embedded Python analyzer works without an extra install. On Apple silicon, sampled analysis automatically uses a matching C++ accelerator if installed. The toolkit ships no binaries for DasGrain. See the [standalone project](https://github.com/dr1pvfx/DasGrain/tree/c2de08a4979ab23d093eadddf4d38c589621d5e2) for the optional accelerator, portable Group, benchmarks and test scripts.

## Tested compatibility

Both **15.0v1** and **17.1v2** passed the following checks on Apple silicon macOS in isolated Nuke terminal sessions.

| Check | Result per Nuke version |
| --- | ---: |
| Open or paste, save and reopen | 357/357 files (292 gizmos, 65 scripts) |
| Native action tests | 17 passed |
| Synthetic image sampling | 213 checked, 39 skipped |
| Mask and exponential blur regressions | 7 passed |
| ExponBlurSimple regressions | 3 passed |

Graph checks compare node names, classes and connected input slots. The image probes use small synthetic patterns. Skips include multi-node scripts, tools without RGBA output and one tool requiring a Card or Axis. Action tests exercise selected callbacks and compare selected rendered results. The [test guide](docs/TESTING.md) explains the fixtures, reproduction commands and detailed limits. The [original tool audit](docs/TOOLS.md) covers all 357 files at the earlier compatibility milestone, before the later grain and filter changes.

Full-frame shot fidelity, temporal behavior on long clips, every GUI interaction, GPU compatibility and performance on production shots remain unverified. Only the two listed Nuke builds and macOS were used for the current checks. The **UVEditor Demo** opens but needs the external geometry `Trex_UVtile_skin.abc` for rendering. The optional Swap to Merge All operation requires `csnuke_tools` and optional Stamps integration requires `stamps`.

## Changes by tool

The fork changes 71 gizmos and six scripts, plus startup and five Python helpers, relative to [upstream 2.2.0 at b6ebfa3](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease/tree/b6ebfa3e88fb8cd00d02bd3f5e74b83da2978d9e). The other 280 tool files are identical to that baseline. This list describes all changed files in the toolkit, including compatibility fixes and updates that can affect renders.

[Grain and mattes](#grain-filters-and-mattes) · [Glow and optics](#glow-light-wrap-and-optical-effects) · [Keying and color](#keying-color-and-channels) · [Tracking and 3D](#tracking-3d-and-deep) · [Animation and utilities](#animation-noise-and-utilities) · [Scripts](#templates-demos-and-expressions) · [Python](#startup-and-python-helpers)

### Grain, filters and mattes

| Tool | Change |
| --- | --- |
| **DasGrain** | Version 3.0. Sampled RGB response fitting, new scatter patterns and mask blending, guarded normalization and OCIO expressions, and preserved response curves on analysis cancellation. |
| **KeymixBBox** | Uses native Keymix bounds for inverted, disconnected or disabled masks. Normal masks restrict foreground bounds to the intersection. With a disjoint normal mask, union retains B's bounds. |
| **Erode_Fine** | Skips subpixel resampling for integer sizes and evaluates the sign of animated erosion per frame. Optional **Blink disk** with Round Filter uses a different footprint for supported channels and radii up to 10 px. It is off by default. |
| **GuidedBlur** | Packs RGB moments and uses a regularized RGB solve to handle nearly singular guides. Includes overscan compatibility, optional **Extend matte bounds** for cropped edges and an **HDR reference** color for very bright low-contrast detail. Both controls use their legacy-compatible settings by default (off and black). |
| **ColorSmear** | Processes alpha-only mask stages, uses direct parameter expressions and handles a missing optional mask input. Corrects the regrain mask channel description to `smearmask.red`. |
| **FractalBlur** | Restricts intermediate matte work to alpha and removes a redundant switch. |
| **RadialDilate** | Reuses the elliptical boundary between scanlines, retaining the original sampling footprint. Skips the kernel at zero size. |
| **X_Sharpen** | Skips work when radius or strength is zero. Guards invalid quality, zero weights and fractional powers of negative ratios. Retains other components in the luminance pass. |
| **X_Denoise** | Guards callbacks during node cleanup and replaces an invalid disable expression with a disabled internal node. |
| **apEdgeCrush** | Updates BlinkScript source serialization for Nuke 15 compatibility and avoids callbacks on detached nodes. |
| **bm_MatteCheck** | Uses the input format for its checkerboard and guards zero checker size. |
| **aPMatte_v2** | Guards shape and input-related controls during node cleanup. |
| **apVignette** | Guards zero aspect ratio and falloff values. |

### Glow, light wrap and optical effects

All six tools with **Fast Gaussian** retain their existing sampling mode by default. Try the alternative individually and compare detailed highlight edges before using it on a shot.

| Tool | Change |
| --- | --- |
| **bm_OpticalGlow** | Adds Fast Gaussian with preserved extent. Guards aspect and division counts and skips unused RGBA work when glow intensity is zero. |
| **bm_OpticalLightwrap** | Adds Fast Gaussian with preserved extent and guards invalid aspect ratios and division counts. |
| **Glow_Exponential** | Combines blur levels in one multi-input sum, skips neutral RGB tint operations and adds Fast Gaussian. |
| **apeGlow** | Safely rebuilds generated blur pairs, protects artist-connected nodes and the Merge mask, skips zero-intensity work and adds Fast Gaussian. |
| **ExponGlow** | Rebuilds blur steps while preserving artist branches and masks, corrects single-step and Include Original averaging, skips zero-intensity work and adds Fast Gaussian. |
| **LightWrapPro** | Both blur banks rebuild safely and keep their own radius laws. Adds Fast Gaussian and skips unused work when amounts reach zero. The background stays available for independent color bleed. |
| **ExponBlurSimple** | Rebuilds generated blur steps safely, protects occupied merge slots and masks, and corrects Average normalization and Include Original routing. |
| **Chromatik** | Reuses rotation and offset calculations, bypasses normalized zero displacement and guards invalid sample counts and zero spectral weights. |
| **ChromaSmear** | Explains the optional `csnuke_tools` dependency when Swap to Merge All is requested. |
| **fxT_ChromaticAberration** | Reports the same optional Merge All dependency in its internal Swap buttons. |
| **Glass** | Reports the optional Merge All dependency. |
| **LensEngine** | Corrects core and corona offset expressions and the horizontal positioning of the extra corona outside the format. |
| **HeatWave** | Refreshes input-dependent controls only on relevant input changes or when opening the panel. |
| **X_Distort** | Guards mask-input callbacks during teardown. |
| **iMorph_v2** | Guards the morph mask control when the node is detached. |
| **waterSchmutz** | Repairs the author link for Python 3. |

### Keying, color and channels

| Tool | Change |
| --- | --- |
| **apDespill** | Preserves the selected image-based limit channel, including alpha. |
| **DespillToColor** | Guards division by zero for invalid green or blue spill factors. |
| **BlacksMatch** | Limits black-control refreshes to relevant input and panel events. |
| **WhiteSoftClip** | Guards black-control updates during initialization and graph cleanup. |
| **LumaKeyer** | Repairs the author link for Python 3. |
| **ColorSampler** | Updates the sampling UI on relevant mode changes and panel display and guards node teardown. |
| **HexColor** | Sets opaque alpha on the RGB swatch. |
| **ChannelCreator** | Fixes Python 2 syntax in Generate Copy. |
| **ID_Extractor** | Shares RGB extraction logic, handles empty and duplicate labels, and renames extracted mattes by the actual Shuffle channel. |
| **h_gradienteditor (GradientEditor)** | Uses Nuke's bundled PySide2 or PySide6 via a compatibility adapter. Opening and selecting stops leave existing curves intact, HSV edits preserve alpha, and at least two stops are retained. |
| **VoronoiGradient** | Guards the gradient callback during node teardown. |

### Tracking, 3D and deep

| Tool | Change |
| --- | --- |
| **CardToTrack (CardToTrack_v7)** | Projects with the connected camera and the actual Reconcile3D instances, preserves the source Card and cleans temporary nodes. Removes busy waiting. |
| **CardToTrack2 (CardToTrack_v9)** | Preserves a connected background on Cancel, restores previous curves and frame ranges on interruption, removes incomplete tabs and scopes baked-node updates to the owner. |
| **CornerPin2D_Matrix** | Skips matrix calculations on unrelated knob changes. |
| **GenerateMatrix4** | Guards the input-format control callback during teardown. |
| **InvertMatrix4** | Removes a stale input callback that referenced a missing internal Constant. |
| **TransformMatrix** | Guards matrix updates during node teardown. |
| **TransformMix** | Limits refreshes to mode and linked Transform edits and provides both Transform names before evaluating Dissolve. |
| **PlanarProjection** | Uses Python 3 iteration and removes duplicate projection calculations and keys. |
| **ImagePlane3D** | Removes an invalid callback registration, restores live Reconcile3D helpers after baking, protects saved corners on failure and guards node cleanup. |
| **aPCard** | Guards dynamic-input callbacks during node cleanup. |
| **Reconcile3DFast** | Repairs the author link for Python 3. |
| **VectorTracker** | Parses signed frame ranges and reports integer progress. Exports sparse keys, static axes and baked expressions to Tracker4. |
| **h_stickit (StickIt)** | Adapts obsolete Python string and timing APIs and avoids module reloads. |
| **Emission** | Declares P and N channels, fixes environment selection and mask routing, protects input callbacks and adds optional **Exact sample bounds** to use each gathered light once and sample pixel centers. Legacy edge sampling is the default. |
| **apDirLight** | Skips unrelated direction-control refreshes. |
| **DeepSampleCount** | Evaluates the previous sum once per count level and rebuilds only its generated count and color nodes, preserving unrelated Expressions. |
| **X_Aton_Volumetrics** | Enforces limits on relevant control edits, leaving unrelated knobs alone. |

### Animation, noise and utilities

| Tool | Change |
| --- | --- |
| **AutoCropTool** | Validates the range and increment, executes CurveTool once and restores the crop curve on failure. |
| **GradMagic** | Removes polling during the four-corner bake and restores previous curves and switches on failure. |
| **FrameHoldSpecial** | Refreshes pause and range controls only for relevant edits. |
| **Looper** | Guards the range callback when a node is detached. |
| **apLoop** | Clamps negative repeat counts without referring to an undefined variable. |
| **waveRetime** | Guards before/after retime controls during initialization and cleanup. |
| **bm_CameraShake** | Readouts follow the selected noise type. Optional **Independent Noise controls** let Shake and Float use their own amplitudes and translations in Noise mode. The original Jitter coupling is the default. |
| **bm_CurveRemapper** | Limits UI refreshes, reads baked extrema safely, restores the input curve on error and maps a flat source range to the new minimum. |
| **bm_NoiseGen** | Outputs the minimum at zero frequency and keeps the square-wave output in range. |
| **CellNoise** | Updates BlinkScript source serialization for Nuke 15 compatibility and guards the distance array at the upper range limit. |
| **P_Noise_Advanced** | Guards the noise UI callback during node cleanup. |
| **Sparky** | Corrects the seed expression to use the time offset control. |
| **Pyclopedia** | Creates the favorites folder on first use. |
| **viewer_render** | Updates frame controls in the GUI only when the mode changes or the panel opens. |

### Templates, demos and expressions

| Script | Change |
| --- | --- |
| **NST_AdvancedKeyingTemplate.nk** | Guards the embedded BlacksMatch control update. |
| **NST_AdvancedKeyingTemplate_Stamps.nk** | Guards BlacksMatch, handles missing Stamps integration and preserves selected channels in both apDespill image-limit paths. |
| **NST_ParticleLights_ExampleScript.nk** | Declares P and N channels in a clean script. |
| **NST_X_Aton_Examples.nk** | Removes a Windows-only font path and obsolete GPU memory setting that prevented pasting. Text uses the local default font. |
| **deepToDepth.nk** | Reads `deep.front` for depth and maps zero depth to infinity. |
| **keying.nk** | Guards zero-sum RGB values during chromaticity ratios and corrects a malformed ratio expression. |

### Startup and Python helpers

| File | Change |
| --- | --- |
| **init.py** | Registers gizmos, Python modules, icons, images and script paths for GUI and terminal Nuke. |
| **menu.py** | Quotes file paths safely in paste commands, adapts the gradient module import, creates VectorTracker by its node class and retains callback names for older saved groups. |
| **NST_ID_Extractor.py** | Centralizes RGB extraction, handles repeated extraction and duplicate labels, and supports renaming mattes by channel. |
| **NST_VectorTracker.py** | Updates range parsing, progress handling and Tracker4 export of sparse, constant and expression-driven positions. |
| **NST_cardToTrack.py** | Uses actual connected inputs and projection nodes, removes busy waiting and cleans up temporary nodes. |
| **NST_cardToTrack_v9.py** | Protects existing connections, baked curves and ranges after interrupted operations and limits associated-output updates to the owning group. Used by the v9 projection tools. |
| **NST_compat.py** | Adds module-local compatibility for StickIt and the Qt5/Qt6 gradient editor, blocks writes during gradient initialization and selection, and preserves stop alpha during HSV edits. |

## Documentation and credits

- [Original installation video](https://youtu.be/MQq9GH3SekA) and [tool wiki](https://creativelyons.github.io/NukeSurvivalToolkit_Wiki/) describe the upstream tools.
- For offline help, unpack the [wiki documentation release](https://github.com/CreativeLyons/NukeSurvivalToolkit_Wiki/releases/) so `NukeSurvivalToolkit/NST_Documentation/index.html` exists. Open **NukeSurvivalToolkit → Documentation** in Nuke.
- [Changelog](CHANGELOG.md), [original audit](docs/TOOLS.md), [test instructions](docs/TESTING.md) and [development guide](DEVELOPMENT.md) provide the release history and technical details.

Thanks to Tony Lyons, Fabian Holtz and all contributing tool authors. Original authors retain credit in their tools. This fork is maintained independently. See the [license](LICENSE) and individual source notices.
