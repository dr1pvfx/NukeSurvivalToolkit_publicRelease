# Testing the Nuke 15.0v1 and 17.1v2 fork

The table below records the [2.2.1 compatibility audit](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/tree/af2d77d965cc62a08ea8c1089e6d4fc5a993dd50). Later releases changed several graphs, including DasGrain. For current checks, see [Run locally](#run-locally), [filter regressions](#dual-version-filter-regressions) and [toolkit integration](#toolkit-integration-checks).

The reference was [CreativeLyons 2.2.0 at b6ebfa3](https://github.com/CreativeLyons/NukeSurvivalToolkit_publicRelease/tree/b6ebfa3e88fb8cd00d02bd3f5e74b83da2978d9e). Both builds ran in isolated terminal sessions on macOS 15.8.3, Apple silicon, using Nuke 17.1v2 and its Python 3.11.11. All inputs were generated locally or supplied with the toolkit.

## Results

| Check | Coverage and result |
| --- | --- |
| Toolbar | Two tests with a simulated menu. The default configuration references 302 distinct files. The optional expression menu adds 50. Five other files were loaded directly |
| Native graph round trip | 357 of 357 files opened or pasted, saved and reopened. Names, node classes and connections by input slot matched after reopening. The scan visited 22,453 nodes including groups and their contents |
| Upstream comparison | Matching graph fingerprints for all 356 comparable files. The upstream X_Aton example failed to paste with a font path and obsolete GPU setting |
| Embedded Python | All 2,337 nonempty button and callback scripts compiled. Upstream had syntax errors in ChannelCreator, LumaKeyer and waterSchmutz |
| Synthetic image checks | 252 candidates. 25 pasted multiple nodes, 13 had no RGBA output and one required a Card or Axis. Of 213 sampled files, 211 matched all 5,034 scalar samples exactly. Two unseeded random expression presets varied |
| Native actions | 17 test functions passed. They cover ID extraction, projection, channel creation, StickIt compatibility, vector export, CardToTrack, glow, despill, loop bounds, crop, OCIO, input controls, interrupted bakes and deep sample counting |
| Gradient UI | Offscreen test with the bundled PySide6, real Qt controls, simulated Nuke knobs and two supplied stops. Opening and selecting caused zero curve writes. Changing saturation preserved alpha. Changing interpolation committed all four channels |

See [the per-tool ledger](TOOLS.md) for node and callback counts, versions, local fixes and pixel coverage.

## Limits and known diagnostics

- A graph check compares structure. It cannot prove the behavior of every knob, evaluate every expression or validate rendered images. Compiling a callback does not exercise every code path.
- The image test uses a 64 × 48 pattern, frames 1–3 and two pixel centers per frame. Fifteen exact matches were zero at all sampled positions. Random outputs are checked for readable finite values and matching channels. These probes cannot certify shot fidelity, temporal behavior on long clips or GPU performance.
- DeepSampleCount is tested separately. The upstream default count did not finish the small probe within the observation window. The fork produced the expected count and swatch for a single deep sample with limits of 5, 48 and 20 while retaining a custom Expression. No speedup ratio is claimed.
- Seven ReadGeo nodes in `NST_UVEditor_demo_clean.nk` reference `./Trex_UVtile_skin.abc`, which is absent from the source distribution. Nuke logs missing-file errors. Supply and relink the geometry to evaluate this demo. The geometry was not rendered.
- The action tests logged a CurveTool warning about setting `autocropdata` during validation and format warnings for temporary CardToTrack Constants using the synthetic format. The corresponding animation and cleanup checks passed.
- Interactive dialogs use controlled answers. The test did not cover artist GUI sessions, external Stamps or csnuke_tools installations, network documentation, every optional plugin, other Nuke builds or other operating systems.

## Run locally

Use a licensed terminal session, a clean test profile and a copy of the checkout. The native scripts **clear the graph repeatedly**. Run them only in a new terminal process. They reject GUI sessions, populated graphs and a mismatched version. Keep results outside the repository. Each output file must be new.

From the fork root, set `NUKE` to the Nuke executable. The example uses a macOS application bundle and an interactive license. Adjust the binary and license flag to suit your installation.

```sh
set -eu
bin=/Applications/Nuke17.1v2/Nuke17.1v2.app/Contents
NUKE="$bin/MacOS/Nuke17.1"
out=$(mktemp -d)
mkdir "$out/home" "$out/scratch"
export HOME="$out/home" TMPDIR="$out/scratch" PYTHONDONTWRITEBYTECODE=1
export FOUNDRY_DISABLE_USAGE_STATS=1
export NUKE_PATH="$PWD/NukeSurvivalToolkit"
unset NST_UPSTREAM NST_ONLY NST_VERSION
python3 tests/test_catalog.py

NST_OUTPUT="$out/audit.jsonl" "$NUKE" -t -i -m 2 tests/nuke_audit.py > "$out/audit.log" 2>&1
NST_OUTPUT="$out/actions.jsonl" "$NUKE" -t -i -m 2 tests/nuke_actions.py > "$out/actions.log" 2>&1
cases=$(cat tests/pixel_cases.txt)
NST_ONLY="$cases" NST_OUTPUT="$out/pixels.jsonl" "$NUKE" -t -i -m 2 tests/nuke_pixels.py > "$out/pixels.log" 2>&1
python3 tests/check_results.py "$out/audit.jsonl" "$out/actions.jsonl" "$out/pixels.jsonl"

PYTHONPATH="$bin/Resources/pythonextensions/site-packages" QT_PLUGIN_PATH="$bin/MacOS/qtplugins" \
  QT_QPA_PLATFORM=offscreen "$bin/MacOS/python3.11" tests/test_gradient.py
```

The verifier checks file hashes, inventory, round trips, callback syntax, actions, finite samples and adjacent logs. Inspect warnings and skipped fixtures separately. It allows only the documented missing geometry diagnostics in the UV demo.

## Compare to upstream

Run this comparison from a checkout of `af2d77d` to reproduce the original audit. It requires identical graph fingerprints and will flag intentional graph changes on current `dev`.

The following uses the local Git history to extract the toolkit from the upstream commit. Use the same test drivers in both checkouts. The reference flag supplies the plugin paths that upstream registered only from the GUI menu.

```sh
mkdir "$out/baseline"
git archive b6ebfa3e88fb8cd00d02bd3f5e74b83da2978d9e NukeSurvivalToolkit | tar -xf - -C "$out/baseline"
cp -R tests "$out/baseline/"
(
  cd "$out/baseline"
  mkdir home scratch
  export HOME="$PWD/home" TMPDIR="$PWD/scratch" NUKE_PATH="$PWD/NukeSurvivalToolkit" NST_UPSTREAM=1
  NST_OUTPUT="$out/base.jsonl" "$NUKE" -t -i -m 2 tests/nuke_audit.py > "$out/base.log" 2>&1
  NST_ONLY="$cases" NST_OUTPUT="$out/reference.jsonl" "$NUKE" -t -i -m 2 tests/nuke_pixels.py > "$out/reference.log" 2>&1
)
python3 tests/check_results.py "$out/audit.jsonl" "$out/actions.jsonl" "$out/pixels.jsonl" \
  --baseline "$out/base.jsonl" --reference "$out/reference.jsonl"
```

Retain the JSONL captures and logs privately for diagnosis. Logs can contain machine paths. The original upstream diagnostics are expected in the reference run and should be reviewed separately.

## Dual-version filter regressions

Run `tests/dual_actions.py` in a fresh, empty Nuke 15.0v1 or 17.1v2 terminal. It registers the local plugin paths, creates synthetic images and uses temporary float EXRs. It clears the graph between tests.

```sh
"$NUKE" --safe -i -t -m 2 "$PWD/tests/dual_actions.py"
```

The KeymixBBox case compares inverted, disabled and disconnected masks against native Keymix in A, B and union modes. It checks float pixels in union mode, restores the normal mask, then separates A from the mask and verifies B’s bounds and the output channels.

Six cases cover ExponGlow and both embedded LightWrapPro blur banks. They check single-step averages, RGBA reference values, repeated step and Include Original changes, inserted artist branches, extra masks and dependent nodes, and script reopening. The two LightWrapPro groups keep their own radius laws.

The 11 revised Groups also passed a separate local comparison against their original toolkit versions on both Nuke builds. Each run checked 54 synthetic 32-bit image cases including input counts, bounding boxes, formats, auxiliary channels and one save/reopen per tool. The maximum difference across these ordinary cases was under 0.000006. Additional crop and overscan comparisons for GuidedBlur were within 0.000044. Near-singular HDR input, animated sign corrections and explicit alternative modes can differ by design.

## Toolkit integration checks

The same audit, action and pixel drivers also support 15.0v1. Set `NST_VERSION=15.0v1` for the Nuke processes and pass `--version 15.0v1` to check_results.py. Keep each version's captures in a separate directory. The offscreen Qt test above uses the 17.1v2 Python environment.

Run `tests/expon_simple.py` in a fresh terminal like dual_actions.py. It checks generated inputs, mask routing, Average normalization and artist connections after a rebuild. The action suite uses rendered float EXRs to check channel changes after edits.

The DasGrain 3 Group comes from [the toolkit drop-in at c2de08a](https://github.com/dr1pvfx/DasGrain/blob/c2de08a4979ab23d093eadddf4d38c589621d5e2/dasgrain/dropin/NST_DasGrain.gizmo). When updating, compare the installed file to that artifact. Run the standalone project's `dasgrain/verify_reads.py` against a temporary copy with this Group as `BDE_DasGrain.nk`. It checks real EXR inputs, pixel aspect, response curves and repeated analysis after scatter.
