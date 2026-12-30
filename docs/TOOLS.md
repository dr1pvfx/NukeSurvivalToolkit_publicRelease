# Changelog by tool at 2.2.1

This table records the [original compatibility audit](https://github.com/dr1pvfx/NukeSurvivalToolkit_publicRelease/tree/af2d77d965cc62a08ea8c1089e6d4fc5a993dd50). See the [current changelog](../CHANGELOG.md#unreleased) for later changes, including DasGrain 3, KeymixBBox and the filter updates.

This inventory covers every gizmo and script in the 17.1v2 test run. Each row passed creation or paste, save and reopen with the same node names, classes and connected input slots. Counts include nested groups. The Python column counts nonempty callback and button scripts compiled in Nuke. A zero means no such scripts were found.

**Menu** identifies default commands, optional expression commands and files available directly. **Pixels** records exact matches to upstream at the sampled positions. “Zero” means all samples were zero in both builds, which gives limited evidence. “Random” marks two nondeterministic expressions. “Graph only” means no paired pixel result. The separate [test notes](TESTING.md) explain the fixtures and limits.

The last column describes local changes. Unchanged tools retain their original versions. Numbers refer to the displayed tool version when available. They do not change the stored Nuke script format or tool identifiers.

## Gizmos (292)

| File | Menu | Nodes | Python | Pixels | Changes and requirements |
| --- | --- | ---: | ---: | --- | --- |
| [NST_AdditiveKeyerPro.gizmo](../NukeSurvivalToolkit/gizmos/NST_AdditiveKeyerPro.gizmo) | Default | 99 | 0 | Match | Unchanged. |
| [NST_aeRefracTHOR.gizmo](../NukeSurvivalToolkit/gizmos/NST_aeRefracTHOR.gizmo) | Default | 164 | 8 | Graph only | Unchanged. |
| [NST_aeRelight2D.gizmo](../NukeSurvivalToolkit/gizmos/NST_aeRelight2D.gizmo) | Default | 43 | 1 | Graph only | Unchanged. |
| [NST_aeShadows.gizmo](../NukeSurvivalToolkit/gizmos/NST_aeShadows.gizmo) | Default | 126 | 12 | Match | Unchanged. |
| [NST_AnimationCurve.gizmo](../NukeSurvivalToolkit/gizmos/NST_AnimationCurve.gizmo) | Default | 2 | 10 | Graph only | Unchanged. |
| [NST_AntiAliasingFilter.gizmo](../NukeSurvivalToolkit/gizmos/NST_AntiAliasingFilter.gizmo) | Default | 29 | 0 | Match | Unchanged. |
| [NST_aPCard.gizmo](../NukeSurvivalToolkit/gizmos/NST_aPCard.gizmo) | Default | 93 | 6 | Graph only | Unchanged. |
| [NST_apChroma.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChroma.gizmo) | Default | 82 | 10 | Match | Unchanged. |
| [NST_apChromaBlurNew.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChromaBlurNew.gizmo) | Default | 44 | 0 | Match | Unchanged. |
| [NST_apChromaMergeNew.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChromaMergeNew.gizmo) | Default | 78 | 0 | Match | Unchanged. |
| [NST_apChromaPremult.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChromaPremult.gizmo) | Default | 38 | 1 | Match | Unchanged. |
| [NST_apChromaTransformNew.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChromaTransformNew.gizmo) | Default | 40 | 1 | Match | Unchanged. |
| [NST_apChromaUnpremult.gizmo](../NukeSurvivalToolkit/gizmos/NST_apChromaUnpremult.gizmo) | Default | 38 | 1 | Match | Unchanged. |
| [NST_apDespill.gizmo](../NukeSurvivalToolkit/gizmos/NST_apDespill.gizmo) | Default | 30 | 2 | Match | 2.0 → 2.1. Preserve the selected image-based limit channel, including alpha. |
| [NST_apDirLight.gizmo](../NukeSurvivalToolkit/gizmos/NST_apDirLight.gizmo) | Default | 13 | 1 | Match | 0.2 → 0.3. Avoid updating direction controls for unrelated events. |
| [NST_apEdgeCrush.gizmo](../NukeSurvivalToolkit/gizmos/NST_apEdgeCrush.gizmo) | Default | 25 | 1 | Match | 0.5 → 0.6. Skip input callbacks after Nuke detaches the node. |
| [NST_apEdgePush.gizmo](../NukeSurvivalToolkit/gizmos/NST_apEdgePush.gizmo) | Default | 54 | 0 | Match | Unchanged. |
| [NST_apeGlow.gizmo](../NukeSurvivalToolkit/gizmos/NST_apeGlow.gizmo) | Default | 53 | 3 | Match | 1.0 → 1.1. Identify generated blur branches by connections. Leave other nodes, occupied slots and the Merge mask intact. |
| [NST_apeScreenClean.gizmo](../NukeSurvivalToolkit/gizmos/NST_apeScreenClean.gizmo) | Default | 18 | 1 | Match | Unchanged. |
| [NST_apeScreenGrow.gizmo](../NukeSurvivalToolkit/gizmos/NST_apeScreenGrow.gizmo) | Default | 45 | 1 | Match | Unchanged. |
| [NST_apFresnel.gizmo](../NukeSurvivalToolkit/gizmos/NST_apFresnel.gizmo) | Default | 14 | 0 | Zero | Unchanged. |
| [NST_apLoop.gizmo](../NukeSurvivalToolkit/gizmos/NST_apLoop.gizmo) | Default | 16 | 5 | Match | 0.1 → 0.2. Clamp a negative repeat count without referencing an undefined variable. |
| [NST_aPMatte_v2.gizmo](../NukeSurvivalToolkit/gizmos/NST_aPMatte_v2.gizmo) | Default | 82 | 3 | Graph only | Unchanged. |
| [NST_apViewerBlocker.gizmo](../NukeSurvivalToolkit/gizmos/NST_apViewerBlocker.gizmo) | Default | 1 | 24 | Match | Unchanged. |
| [NST_apVignette.gizmo](../NukeSurvivalToolkit/gizmos/NST_apVignette.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_AutoCropTool.gizmo](../NukeSurvivalToolkit/gizmos/NST_AutoCropTool.gizmo) | Default | 23 | 13 | Match | 03 → 04. Run CurveTool once for a validated range. Restore the previous crop curve if execution fails. |
| [NST_AutoFlare2.gizmo](../NukeSurvivalToolkit/gizmos/NST_AutoFlare2.gizmo) | Default | 446 | 21 | Match | Unchanged. |
| [NST_BBoxToFormat.gizmo](../NukeSurvivalToolkit/gizmos/NST_BBoxToFormat.gizmo) | Default | 16 | 3 | Match | Unchanged. |
| [NST_BeautifulSkin.gizmo](../NukeSurvivalToolkit/gizmos/NST_BeautifulSkin.gizmo) | Default | 20 | 0 | Match | Unchanged. |
| [NST_BiasedSaturation.gizmo](../NukeSurvivalToolkit/gizmos/NST_BiasedSaturation.gizmo) | Default | 26 | 0 | Match | Unchanged. |
| [NST_BinaryAlpha.gizmo](../NukeSurvivalToolkit/gizmos/NST_BinaryAlpha.gizmo) | Default | 5 | 0 | Match | Unchanged. |
| [NST_BlacksExpon.gizmo](../NukeSurvivalToolkit/gizmos/NST_BlacksExpon.gizmo) | Default | 210 | 13 | Graph only | Unchanged. |
| [NST_BlacksMatch.gizmo](../NukeSurvivalToolkit/gizmos/NST_BlacksMatch.gizmo) | Default | 152 | 3 | Match | 10 → 11. Refresh the black controls only on relevant edits and panel display. |
| [NST_bm_CameraShake.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_CameraShake.gizmo) | Default | 98 | 20 | Match | Unchanged. |
| [NST_bm_CurveRemapper.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_CurveRemapper.gizmo) | Default | 2 | 2 | Graph only | Unchanged. |
| [NST_bm_MatteCheck.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_MatteCheck.gizmo) | Default | 23 | 1 | Match | Unchanged. |
| [NST_bm_NoiseGen.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_NoiseGen.gizmo) | Default | 2 | 1 | Graph only | Unchanged. |
| [NST_bm_OpticalGlow.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_OpticalGlow.gizmo) | Default | 38 | 0 | Match | Unchanged. |
| [NST_bm_OpticalLightwrap.gizmo](../NukeSurvivalToolkit/gizmos/NST_bm_OpticalLightwrap.gizmo) | Default | 46 | 0 | Match | Unchanged. |
| [NST_BokehBuilder.gizmo](../NukeSurvivalToolkit/gizmos/NST_BokehBuilder.gizmo) | Default | 208 | 98 | Graph only | Unchanged. |
| [NST_C44Kernel.gizmo](../NukeSurvivalToolkit/gizmos/NST_C44Kernel.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_CameraNormals.gizmo](../NukeSurvivalToolkit/gizmos/NST_CameraNormals.gizmo) | Default | 31 | 2 | Graph only | Unchanged. |
| [NST_CardToTrack.gizmo](../NukeSurvivalToolkit/gizmos/NST_CardToTrack.gizmo) | Default | 108 | 78 | Graph only | 4.0 → 4.1. Project with the connected camera and the actual Reconcile3D instances. Preserve the source Card, clean up temporary nodes and remove the busy wait. |
| [NST_CardToTrack2.gizmo](../NukeSurvivalToolkit/gizmos/NST_CardToTrack2.gizmo) | Default | 134 | 174 | Graph only | 9.6 → 9.7. Keep the connected background on Cancel. Restore curves and existing frame ranges after interruptions and remove incomplete tabs. Keep updates scoped to the owning group. |
| [NST_CatsEyeDefocus.gizmo](../NukeSurvivalToolkit/gizmos/NST_CatsEyeDefocus.gizmo) | Default | 46 | 0 | Match | Unchanged. |
| [NST_CellNoise.gizmo](../NukeSurvivalToolkit/gizmos/NST_CellNoise.gizmo) | Default | 14 | 3 | Match | Unchanged. |
| [NST_ChannelCombiner.gizmo](../NukeSurvivalToolkit/gizmos/NST_ChannelCombiner.gizmo) | Default | 23 | 0 | Zero | Unchanged. |
| [NST_ChannelControl.gizmo](../NukeSurvivalToolkit/gizmos/NST_ChannelControl.gizmo) | Default | 18 | 0 | Match | Unchanged. |
| [NST_ChannelCreator.gizmo](../NukeSurvivalToolkit/gizmos/NST_ChannelCreator.gizmo) | Default | 4 | 2 | Match | 02 → 03. Fix the Python 2 print statement that stopped Generate Copy. |
| [NST_ChromaSmear.gizmo](../NukeSurvivalToolkit/gizmos/NST_ChromaSmear.gizmo) | Default | 52 | 2 | Match | Explain the optional csnuke_tools dependency when Swap is unavailable. |
| [NST_Chromatik.gizmo](../NukeSurvivalToolkit/gizmos/NST_Chromatik.gizmo) | Default | 31 | 3 | Match | Unchanged. |
| [NST_ColorCopy.gizmo](../NukeSurvivalToolkit/gizmos/NST_ColorCopy.gizmo) | Default | 69 | 1 | Match | Unchanged. |
| [NST_ColorSampler.gizmo](../NukeSurvivalToolkit/gizmos/NST_ColorSampler.gizmo) | Default | 49 | 6 | Match | 0.7 → 0.8. Update the sampling UI on mode changes and panel display. Avoid accessing the node during teardown. |
| [NST_ColorSmear.gizmo](../NukeSurvivalToolkit/gizmos/NST_ColorSmear.gizmo) | Default | 80 | 0 | Match | Unchanged. |
| [NST_ConstantPro.gizmo](../NukeSurvivalToolkit/gizmos/NST_ConstantPro.gizmo) | Default | 26 | 19 | Zero | Unchanged. |
| [NST_ContactSheetAuto.gizmo](../NukeSurvivalToolkit/gizmos/NST_ContactSheetAuto.gizmo) | Default | 1 | 0 | Match | Unchanged. |
| [NST_Contrast.gizmo](../NukeSurvivalToolkit/gizmos/NST_Contrast.gizmo) | Default | 23 | 0 | Match | Unchanged. |
| [NST_ConvertPNZ.gizmo](../NukeSurvivalToolkit/gizmos/NST_ConvertPNZ.gizmo) | Default | 60 | 7 | Graph only | Unchanged. |
| [NST_ConvolutionMatrix.gizmo](../NukeSurvivalToolkit/gizmos/NST_ConvolutionMatrix.gizmo) | Default | 59 | 1 | Match | Unchanged. |
| [NST_CornerPin2D_Matrix.gizmo](../NukeSurvivalToolkit/gizmos/NST_CornerPin2D_Matrix.gizmo) | Default | 5 | 7 | Match | Skip matrix calculations on unrelated knob changes. |
| [NST_CProject.gizmo](../NukeSurvivalToolkit/gizmos/NST_CProject.gizmo) | Default | 9 | 8 | Zero | Unchanged. |
| [NST_CProject2.gizmo](../NukeSurvivalToolkit/gizmos/NST_CProject2.gizmo) | Default | 12 | 10 | Match | Unchanged. |
| [NST_CrossProductVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_CrossProductVector2.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_CrossProductVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_CrossProductVector3.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_DasGrain.gizmo](../NukeSurvivalToolkit/gizmos/NST_DasGrain.gizmo) | Default | 171 | 14 | Match | 1.8 → 1.9. Use value comparison for empty text. Synchronize OCIO controls only when the matching nodes are available. |
| [NST_Deep2VP.gizmo](../NukeSurvivalToolkit/gizmos/NST_Deep2VP.gizmo) | Default | 140 | 4 | Graph only | Unchanged. |
| [NST_Deep2VPosition.gizmo](../NukeSurvivalToolkit/gizmos/NST_Deep2VPosition.gizmo) | Default | 17 | 5 | Graph only | Unchanged. |
| [NST_DeepBoolean.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepBoolean.gizmo) | Default | 70 | 6 | Zero | Unchanged. |
| [NST_DeepCopyBBox.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepCopyBBox.gizmo) | Default | 5 | 0 | Match | Unchanged. |
| [NST_DeepCropSoft.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepCropSoft.gizmo) | Default | 68 | 2 | Zero | Unchanged. |
| [NST_DeepFromDepth.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepFromDepth.gizmo) | Default | 7 | 0 | Match | Unchanged. |
| [NST_DeepFromPosition.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepFromPosition.gizmo) | Default | 16 | 1 | Graph only | Unchanged. |
| [NST_DeepHoldoutSmoother.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepHoldoutSmoother.gizmo) | Default | 41 | 1 | Match | Unchanged. |
| [NST_DeepKeyMix.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepKeyMix.gizmo) | Default | 33 | 1 | Match | Unchanged. |
| [NST_DeepMerge_Advanced.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepMerge_Advanced.gizmo) | Default | 15 | 0 | Match | Unchanged. |
| [NST_DeepRecolorMatte.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepRecolorMatte.gizmo) | Default | 9 | 4 | Match | Unchanged. |
| [NST_DeepSampleCount.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepSampleCount.gizmo) | Default | 43 | 2 | Count test | 1.3 → 1.4. Evaluate the previous sum once per level. Rebuild only generated count and color nodes on count changes. Tested with one deep sample at limits 5, 48 and 20. |
| [NST_DeepSer.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeepSer.gizmo) | Default | 55 | 8 | Match | Unchanged. |
| [NST_DeflickerVelocity.gizmo](../NukeSurvivalToolkit/gizmos/NST_DeflickerVelocity.gizmo) | Default | 122 | 0 | Match | Unchanged. |
| [NST_DefocusSwirlyBokeh.gizmo](../NukeSurvivalToolkit/gizmos/NST_DefocusSwirlyBokeh.gizmo) | Default | 33 | 0 | Match | Unchanged. |
| [NST_deHaze.gizmo](../NukeSurvivalToolkit/gizmos/NST_deHaze.gizmo) | Default | 43 | 0 | Match | Unchanged. |
| [NST_DespillToColor.gizmo](../NukeSurvivalToolkit/gizmos/NST_DespillToColor.gizmo) | Default | 25 | 0 | Match | Unchanged. |
| [NST_Diffusion.gizmo](../NukeSurvivalToolkit/gizmos/NST_Diffusion.gizmo) | Default | 20 | 1 | Match | Unchanged. |
| [NST_DirectionalBlur.gizmo](../NukeSurvivalToolkit/gizmos/NST_DirectionalBlur.gizmo) | Default | 53 | 0 | Match | Unchanged. |
| [NST_Distance3D.gizmo](../NukeSurvivalToolkit/gizmos/NST_Distance3D.gizmo) | Default | 5 | 0 | Graph only | Unchanged. |
| [NST_DistanceBetween_CS.gizmo](../NukeSurvivalToolkit/gizmos/NST_DistanceBetween_CS.gizmo) | Default | 10 | 1 | Graph only | Unchanged. |
| [NST_DotProductVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_DotProductVector2.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_DotProductVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_DotProductVector3.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_DummyCam.gizmo](../NukeSurvivalToolkit/gizmos/NST_DummyCam.gizmo) | Default | 1 | 1 | Graph only | Unchanged. |
| [NST_DVP_Shader.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVP_Shader.gizmo) | Default | 37 | 2 | Graph only | Unchanged. |
| [NST_DVP_ToonShader.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVP_ToonShader.gizmo) | Default | 36 | 3 | Graph only | Unchanged. |
| [NST_DVPattern.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPattern.gizmo) | Default | 69 | 3 | Graph only | Unchanged. |
| [NST_DVPColorCorrect.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPColorCorrect.gizmo) | Default | 18 | 2 | Graph only | Unchanged. |
| [NST_DVPfresnel.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPfresnel.gizmo) | Default | 21 | 3 | Graph only | Unchanged. |
| [NST_DVPmatte.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPmatte.gizmo) | Default | 90 | 7 | Graph only | Unchanged. |
| [NST_DVPortal.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPortal.gizmo) | Default | 5 | 2 | Graph only | Unchanged. |
| [NST_DVPrelight.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPrelight.gizmo) | Default | 117 | 3 | Graph only | Unchanged. |
| [NST_DVPrelightPT.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPrelightPT.gizmo) | Default | 145 | 4 | Graph only | Unchanged. |
| [NST_DVProjection.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVProjection.gizmo) | Default | 107 | 10 | Graph only | Unchanged. |
| [NST_DVPscene.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPscene.gizmo) | Default | 48 | 3 | Graph only | Unchanged. |
| [NST_DVPsetLight.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPsetLight.gizmo) | Default | 11 | 1 | Graph only | Unchanged. |
| [NST_DVPToImage.gizmo](../NukeSurvivalToolkit/gizmos/NST_DVPToImage.gizmo) | Default | 22 | 2 | Graph only | Unchanged. |
| [NST_Edge.gizmo](../NukeSurvivalToolkit/gizmos/NST_Edge.gizmo) | Default | 134 | 2 | Graph only | Unchanged. |
| [NST_Edge_Expand.gizmo](../NukeSurvivalToolkit/gizmos/NST_Edge_Expand.gizmo) | Default | 229 | 2 | Graph only | Unchanged. |
| [NST_Edge_RimLight.gizmo](../NukeSurvivalToolkit/gizmos/NST_Edge_RimLight.gizmo) | Default | 44 | 1 | Match | Unchanged. |
| [NST_EdgeDetectAlias.gizmo](../NukeSurvivalToolkit/gizmos/NST_EdgeDetectAlias.gizmo) | Default | 19 | 0 | Zero | Unchanged. |
| [NST_EdgeDetectPRO.gizmo](../NukeSurvivalToolkit/gizmos/NST_EdgeDetectPRO.gizmo) | Default | 55 | 0 | Match | Unchanged. |
| [NST_EdgeFromAlpha.gizmo](../NukeSurvivalToolkit/gizmos/NST_EdgeFromAlpha.gizmo) | Default | 17 | 0 | Match | Unchanged. |
| [NST_Emission.gizmo](../NukeSurvivalToolkit/gizmos/NST_Emission.gizmo) | Default | 131 | 3 | Graph only | 1.2 → 1.3. Declare the P and N channels so a fresh script resolves them. |
| [NST_EnvReflect_BB.gizmo](../NukeSurvivalToolkit/gizmos/NST_EnvReflect_BB.gizmo) | Default | 21 | 0 | Zero | Unchanged. |
| [NST_Erode_Fine.gizmo](../NukeSurvivalToolkit/gizmos/NST_Erode_Fine.gizmo) | Default | 42 | 0 | Match | Unchanged. |
| [NST_ErodeSmooth.gizmo](../NukeSurvivalToolkit/gizmos/NST_ErodeSmooth.gizmo) | Default | 10 | 9 | Match | Unchanged. |
| [NST_ExponBlurSimple.gizmo](../NukeSurvivalToolkit/gizmos/NST_ExponBlurSimple.gizmo) | Default | 85 | 6 | Match | Unchanged. |
| [NST_ExponGlow.gizmo](../NukeSurvivalToolkit/gizmos/NST_ExponGlow.gizmo) | Default | 111 | 6 | Match | Unchanged. |
| [NST_F_P_Project.gizmo](../NukeSurvivalToolkit/gizmos/NST_F_P_Project.gizmo) | Default | 41 | 4 | Graph only | Unchanged. |
| [NST_F_P_Ramp.gizmo](../NukeSurvivalToolkit/gizmos/NST_F_P_Ramp.gizmo) | Default | 57 | 3 | Graph only | Unchanged. |
| [NST_FastComplexityDistort.gizmo](../NukeSurvivalToolkit/gizmos/NST_FastComplexityDistort.gizmo) | Default | 27 | 0 | Match | Unchanged. |
| [NST_FillSampler.gizmo](../NukeSurvivalToolkit/gizmos/NST_FillSampler.gizmo) | Default | 349 | 0 | Graph only | Unchanged. |
| [NST_FlareSuperStar.gizmo](../NukeSurvivalToolkit/gizmos/NST_FlareSuperStar.gizmo) | Default | 153 | 0 | Match | Unchanged. |
| [NST_FractalBlur.gizmo](../NukeSurvivalToolkit/gizmos/NST_FractalBlur.gizmo) | Default | 31 | 0 | Match | Unchanged. |
| [NST_FrameFiller.gizmo](../NukeSurvivalToolkit/gizmos/NST_FrameFiller.gizmo) | Default | 10 | 7 | Match | Unchanged. |
| [NST_FrameHoldSpecial.gizmo](../NukeSurvivalToolkit/gizmos/NST_FrameHoldSpecial.gizmo) | Default | 13 | 4 | Match | 2.3 → 2.4. Update pause and range controls only for edits that affect them. |
| [NST_FrameMedian.gizmo](../NukeSurvivalToolkit/gizmos/NST_FrameMedian.gizmo) | Default | 26 | 2 | Match | Unchanged. |
| [NST_fxT_ChromaticAberration.gizmo](../NukeSurvivalToolkit/gizmos/NST_fxT_ChromaticAberration.gizmo) | Default | 150 | 11 | Match | 3.1 → 3.2. Report the optional csnuke_tools requirement on Swap. |
| [NST_GammaPlus.gizmo](../NukeSurvivalToolkit/gizmos/NST_GammaPlus.gizmo) | Default | 35 | 5 | Match | Unchanged. |
| [NST_GenerateMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_GenerateMatrix4.gizmo) | Default | 16 | 1 | Graph only | Unchanged. |
| [NST_GenerateSTMap.gizmo](../NukeSurvivalToolkit/gizmos/NST_GenerateSTMap.gizmo) | Default | 5 | 0 | Match | Unchanged. |
| [NST_GeoToPoints.gizmo](../NukeSurvivalToolkit/gizmos/NST_GeoToPoints.gizmo) | Default | 4 | 3 | Graph only | Unchanged. |
| [NST_Glass.gizmo](../NukeSurvivalToolkit/gizmos/NST_Glass.gizmo) | Default | 47 | 6 | Match | Report the missing optional csnuke_tools module when Swap is requested. |
| [NST_Glow_Exponential.gizmo](../NukeSurvivalToolkit/gizmos/NST_Glow_Exponential.gizmo) | Default | 77 | 1 | Match | Unchanged. |
| [NST_GlueP.gizmo](../NukeSurvivalToolkit/gizmos/NST_GlueP.gizmo) | Default | 16 | 1 | Graph only | Unchanged. |
| [NST_GodRaysProjector.gizmo](../NukeSurvivalToolkit/gizmos/NST_GodRaysProjector.gizmo) | Default | 83 | 2 | Graph only | Unchanged. |
| [NST_GradeLayerPass.gizmo](../NukeSurvivalToolkit/gizmos/NST_GradeLayerPass.gizmo) | Default | 25 | 0 | Match | Unchanged. |
| [NST_GradMagic.gizmo](../NukeSurvivalToolkit/gizmos/NST_GradMagic.gizmo) | Default | 82 | 43 | Match | 05 → 06. Remove polling during the four-corner bake. Restore the previous curves and switches on failure. |
| [NST_Grain_Advanced.gizmo](../NukeSurvivalToolkit/gizmos/NST_Grain_Advanced.gizmo) | Default | 25 | 0 | Match | Unchanged. |
| [NST_GUI_Switch.gizmo](../NukeSurvivalToolkit/gizmos/NST_GUI_Switch.gizmo) | Default | 5 | 1 | Graph only | Unchanged. |
| [NST_GuidedBlur.gizmo](../NukeSurvivalToolkit/gizmos/NST_GuidedBlur.gizmo) | Default | 109 | 1 | Match | Unchanged. |
| [NST_h_gradienteditor.gizmo](../NukeSurvivalToolkit/gizmos/NST_h_gradienteditor.gizmo) | Default | 31 | 6 | Match | 0.9 → 0.10. Keep opening and selecting stops from rewriting curves. Preserve alpha on slider edits and keep at least two stops. |
| [NST_h_silk.gizmo](../NukeSurvivalToolkit/gizmos/NST_h_silk.gizmo) | Default | 50 | 0 | Match | Unchanged. |
| [NST_h_stickit.gizmo](../NukeSurvivalToolkit/gizmos/NST_h_stickit.gizmo) | Default | 35 | 33 | Graph only | 2.0 → 2.1. Adapt removed string.split and time.clock calls within the helper and avoid module reloads. |
| [NST_Halation.gizmo](../NukeSurvivalToolkit/gizmos/NST_Halation.gizmo) | Default | 40 | 0 | Match | Unchanged. |
| [NST_HeatWave.gizmo](../NukeSurvivalToolkit/gizmos/NST_HeatWave.gizmo) | Default | 157 | 2 | Match | 4.0 → 4.1. Limit input-dependent control refreshes to relevant input and panel changes. |
| [NST_HexColor.gizmo](../NukeSurvivalToolkit/gizmos/NST_HexColor.gizmo) | Default | 6 | 2 | Match | 1.0 → 1.1. Use opaque alpha for the RGB swatch instead of reading a nonexistent fourth component. |
| [NST_HighlightSuppress.gizmo](../NukeSurvivalToolkit/gizmos/NST_HighlightSuppress.gizmo) | Default | 31 | 0 | Match | Unchanged. |
| [NST_HighPass.gizmo](../NukeSurvivalToolkit/gizmos/NST_HighPass.gizmo) | Default | 22 | 1 | Match | Unchanged. |
| [NST_HSL_Tool.gizmo](../NukeSurvivalToolkit/gizmos/NST_HSL_Tool.gizmo) | Default | 26 | 0 | Match | Unchanged. |
| [NST_iBlurU.gizmo](../NukeSurvivalToolkit/gizmos/NST_iBlurU.gizmo) | Default | 588 | 0 | Graph only | Unchanged. |
| [NST_iConvolve.gizmo](../NukeSurvivalToolkit/gizmos/NST_iConvolve.gizmo) | Default | 12 | 3 | Match | Unchanged. |
| [NST_ID_Extractor.gizmo](../NukeSurvivalToolkit/gizmos/NST_ID_Extractor.gizmo) | Default | 7 | 6 | Match | Share RGB extraction logic. Handle empty and duplicate labels and rename by the actual Shuffle channel. |
| [NST_iErode.gizmo](../NukeSurvivalToolkit/gizmos/NST_iErode.gizmo) | Default | 211 | 1 | Graph only | Unchanged. |
| [NST_IIDistort.gizmo](../NukeSurvivalToolkit/gizmos/NST_IIDistort.gizmo) | Default | 14 | 0 | Match | Unchanged. |
| [NST_ImagePlane3D.gizmo](../NukeSurvivalToolkit/gizmos/NST_ImagePlane3D.gizmo) | Default | 86 | 24 | Match | 2.0 → 2.1. Remove an invalid callback registration. Restore live Reconcile3D helpers after baking, protect saved corners on failure and handle node teardown. |
| [NST_iMorph.gizmo](../NukeSurvivalToolkit/gizmos/NST_iMorph.gizmo) | Default | 223 | 1 | Graph only | Unchanged. |
| [NST_iMorph_v2.gizmo](../NukeSurvivalToolkit/gizmos/NST_iMorph_v2.gizmo) | File | 26 | 1 | Zero | 1.0 → 1.1. Skip the mask callback on detached nodes. The kernel is unchanged. |
| [NST_InjectMatteChannel.gizmo](../NukeSurvivalToolkit/gizmos/NST_InjectMatteChannel.gizmo) | Default | 5 | 4 | Match | Unchanged. |
| [NST_InverseMatrix33.gizmo](../NukeSurvivalToolkit/gizmos/NST_InverseMatrix33.gizmo) | Default | 4 | 1 | Graph only | Unchanged. |
| [NST_InverseMatrix44.gizmo](../NukeSurvivalToolkit/gizmos/NST_InverseMatrix44.gizmo) | Default | 4 | 1 | Graph only | Unchanged. |
| [NST_InvertAxis.gizmo](../NukeSurvivalToolkit/gizmos/NST_InvertAxis.gizmo) | Default | 6 | 0 | Graph only | Unchanged. |
| [NST_InvertMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_InvertMatrix4.gizmo) | Default | 36 | 1 | Graph only | Unchanged. |
| [NST_iTransform_ae.gizmo](../NukeSurvivalToolkit/gizmos/NST_iTransform_ae.gizmo) | Default | 23 | 5 | Match | Unchanged. |
| [NST_ITransformU.gizmo](../NukeSurvivalToolkit/gizmos/NST_ITransformU.gizmo) | File | 36 | 2 | Match | Unchanged. |
| [NST_KeyChew.gizmo](../NukeSurvivalToolkit/gizmos/NST_KeyChew.gizmo) | Default | 14 | 1 | Match | Unchanged. |
| [NST_KeymixBBox.gizmo](../NukeSurvivalToolkit/gizmos/NST_KeymixBBox.gizmo) | Default | 9 | 0 | Match | Unchanged. |
| [NST_KillOutline.gizmo](../NukeSurvivalToolkit/gizmos/NST_KillOutline.gizmo) | Default | 111 | 0 | Match | Unchanged. |
| [NST_LabelFromRead.gizmo](../NukeSurvivalToolkit/gizmos/NST_LabelFromRead.gizmo) | Default | 10 | 0 | Match | Unchanged. |
| [NST_LensEngine.gizmo](../NukeSurvivalToolkit/gizmos/NST_LensEngine.gizmo) | Default | 1950 | 86 | Graph only | Unchanged. |
| [NST_Lightning3D.gizmo](../NukeSurvivalToolkit/gizmos/NST_Lightning3D.gizmo) | Default | 38 | 0 | Graph only | Unchanged. |
| [NST_LightSwitch.gizmo](../NukeSurvivalToolkit/gizmos/NST_LightSwitch.gizmo) | Default | 165 | 3 | Match | Unchanged. |
| [NST_LightWrapPro.gizmo](../NukeSurvivalToolkit/gizmos/NST_LightWrapPro.gizmo) | Default | 246 | 12 | Match | Unchanged. |
| [NST_LineTool.gizmo](../NukeSurvivalToolkit/gizmos/NST_LineTool.gizmo) | Default | 15 | 0 | Zero | Unchanged. |
| [NST_Looper.gizmo](../NukeSurvivalToolkit/gizmos/NST_Looper.gizmo) | Default | 25 | 1 | Match | 1.2 → 1.3. Skip the loop-range callback after Nuke detaches the node. |
| [NST_LumaGrain.gizmo](../NukeSurvivalToolkit/gizmos/NST_LumaGrain.gizmo) | Default | 57 | 1 | Match | Unchanged. |
| [NST_LumaKeyer.gizmo](../NukeSurvivalToolkit/gizmos/NST_LumaKeyer.gizmo) | Default | 23 | 11 | Match | Open the author link with Python 3 webbrowser. |
| [NST_LumaToVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_LumaToVector3.gizmo) | Default | 30 | 0 | Match | Unchanged. |
| [NST_MagnitudeVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_MagnitudeVector2.gizmo) | Default | 9 | 0 | Match | Unchanged. |
| [NST_MagnitudeVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_MagnitudeVector3.gizmo) | Default | 9 | 0 | Match | Unchanged. |
| [NST_Matrix4x4_Inverse.gizmo](../NukeSurvivalToolkit/gizmos/NST_Matrix4x4_Inverse.gizmo) | Default | 18 | 5 | Graph only | Unchanged. |
| [NST_Matrix4x4Math.gizmo](../NukeSurvivalToolkit/gizmos/NST_Matrix4x4Math.gizmo) | Default | 10 | 0 | Graph only | Unchanged. |
| [NST_MECfiller.gizmo](../NukeSurvivalToolkit/gizmos/NST_MECfiller.gizmo) | Default | 812 | 0 | Graph only | Unchanged. |
| [NST_MergeAll.gizmo](../NukeSurvivalToolkit/gizmos/NST_MergeAll.gizmo) | Default | 11 | 0 | Match | Unchanged. |
| [NST_MergeAtmos.gizmo](../NukeSurvivalToolkit/gizmos/NST_MergeAtmos.gizmo) | Default | 18 | 0 | Match | Unchanged. |
| [NST_MergeBlend.gizmo](../NukeSurvivalToolkit/gizmos/NST_MergeBlend.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_MirrorBorder.gizmo](../NukeSurvivalToolkit/gizmos/NST_MirrorBorder.gizmo) | Default | 71 | 15 | Match | Unchanged. |
| [NST_MirrorDimension.gizmo](../NukeSurvivalToolkit/gizmos/NST_MirrorDimension.gizmo) | Default | 11 | 1 | Graph only | Unchanged. |
| [NST_MonochromePlus.gizmo](../NukeSurvivalToolkit/gizmos/NST_MonochromePlus.gizmo) | Default | 11 | 0 | Match | Unchanged. |
| [NST_MorphDissolve.gizmo](../NukeSurvivalToolkit/gizmos/NST_MorphDissolve.gizmo) | Default | 51 | 0 | Match | Unchanged. |
| [NST_MotionBlurPaint.gizmo](../NukeSurvivalToolkit/gizmos/NST_MotionBlurPaint.gizmo) | Default | 28 | 14 | Match | Unchanged. |
| [NST_mScatterGeo.gizmo](../NukeSurvivalToolkit/gizmos/NST_mScatterGeo.gizmo) | Default | 22 | 13 | Graph only | Unchanged. |
| [NST_MultiplyVector3Matrix3.gizmo](../NukeSurvivalToolkit/gizmos/NST_MultiplyVector3Matrix3.gizmo) | Default | 14 | 0 | Graph only | Unchanged. |
| [NST_N_Reflection.gizmo](../NukeSurvivalToolkit/gizmos/NST_N_Reflection.gizmo) | Default | 14 | 0 | Zero | Unchanged. |
| [NST_NAN_INF_Killer.gizmo](../NukeSurvivalToolkit/gizmos/NST_NAN_INF_Killer.gizmo) | Default | 64 | 0 | Match | Unchanged. |
| [NST_Noise3D_spin.gizmo](../NukeSurvivalToolkit/gizmos/NST_Noise3D_spin.gizmo) | Default | 35 | 0 | Match | Unchanged. |
| [NST_Noise3DTexture.gizmo](../NukeSurvivalToolkit/gizmos/NST_Noise3DTexture.gizmo) | Default | 33 | 2 | Graph only | Unchanged. |
| [NST_NoiseAdvanced.gizmo](../NukeSurvivalToolkit/gizmos/NST_NoiseAdvanced.gizmo) | Default | 11 | 2 | Match | Unchanged. |
| [NST_NormalizeVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_NormalizeVector2.gizmo) | Default | 10 | 0 | Match | Unchanged. |
| [NST_NormalizeVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_NormalizeVector3.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_NormalsRotate.gizmo](../NukeSurvivalToolkit/gizmos/NST_NormalsRotate.gizmo) | Default | 21 | 7 | Match | Unchanged. |
| [NST_NukeZ.gizmo](../NukeSurvivalToolkit/gizmos/NST_NukeZ.gizmo) | Default | 2 | 18 | Graph only | Unchanged. |
| [NST_origami.gizmo](../NukeSurvivalToolkit/gizmos/NST_origami.gizmo) | Default | 20 | 23 | Graph only | Unchanged. |
| [NST_P2N.gizmo](../NukeSurvivalToolkit/gizmos/NST_P2N.gizmo) | Default | 31 | 7 | Graph only | Unchanged. |
| [NST_P2Z.gizmo](../NukeSurvivalToolkit/gizmos/NST_P2Z.gizmo) | Default | 31 | 6 | Graph only | Unchanged. |
| [NST_P_Noise_Advanced.gizmo](../NukeSurvivalToolkit/gizmos/NST_P_Noise_Advanced.gizmo) | Default | 49 | 2 | Match | 1.02 → 1.03. Skip the noise UI callback after node detachment. |
| [NST_ParticleKiller.gizmo](../NukeSurvivalToolkit/gizmos/NST_ParticleKiller.gizmo) | Default | 5 | 2 | Graph only | Unchanged. |
| [NST_ParticleLights.gizmo](../NukeSurvivalToolkit/gizmos/NST_ParticleLights.gizmo) | Default | 42 | 0 | Graph only | Unchanged. |
| [NST_PerspectiveGuide.gizmo](../NukeSurvivalToolkit/gizmos/NST_PerspectiveGuide.gizmo) | Default | 35 | 109 | Match | Unchanged. |
| [NST_PlanarProjection.gizmo](../NukeSurvivalToolkit/gizmos/NST_PlanarProjection.gizmo) | Default | 16 | 18 | Match | Use Python 3 iteration and remove duplicate projection calculations and keys. |
| [NST_PlotScanline.gizmo](../NukeSurvivalToolkit/gizmos/NST_PlotScanline.gizmo) | Default | 17 | 0 | Match | Unchanged. |
| [NST_PointCloudKeyer.gizmo](../NukeSurvivalToolkit/gizmos/NST_PointCloudKeyer.gizmo) | Default | 50 | 1 | Graph only | Unchanged. |
| [NST_PosMatte_MJ.gizmo](../NukeSurvivalToolkit/gizmos/NST_PosMatte_MJ.gizmo) | Default | 43 | 8 | Graph only | Unchanged. |
| [NST_PosPattern_MJ.gizmo](../NukeSurvivalToolkit/gizmos/NST_PosPattern_MJ.gizmo) | Default | 34 | 2 | Zero | Unchanged. |
| [NST_PosProjection_MJ.gizmo](../NukeSurvivalToolkit/gizmos/NST_PosProjection_MJ.gizmo) | Default | 43 | 8 | Graph only | Unchanged. |
| [NST_ProductMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_ProductMatrix4.gizmo) | Default | 9 | 0 | Graph only | Unchanged. |
| [NST_Pyclopedia.gizmo](../NukeSurvivalToolkit/gizmos/NST_Pyclopedia.gizmo) | Default | 4 | 9 | Graph only | 1.4 → 1.5. Create the favorites folder on first use. |
| [NST_Python_and_TCL.gizmo](../NukeSurvivalToolkit/gizmos/NST_Python_and_TCL.gizmo) | Default | 32 | 4 | Graph only | Unchanged. |
| [NST_RadialAdvanced.gizmo](../NukeSurvivalToolkit/gizmos/NST_RadialAdvanced.gizmo) | Default | 31 | 0 | Match | Unchanged. |
| [NST_RadialDilate.gizmo](../NukeSurvivalToolkit/gizmos/NST_RadialDilate.gizmo) | Default | 10 | 0 | Graph only | Unchanged. |
| [NST_RainMaker.gizmo](../NukeSurvivalToolkit/gizmos/NST_RainMaker.gizmo) | Default | 117 | 0 | Graph only | Unchanged. |
| [NST_Randomizer.gizmo](../NukeSurvivalToolkit/gizmos/NST_Randomizer.gizmo) | Default | 4 | 1 | Match | Unchanged. |
| [NST_RankFilter.gizmo](../NukeSurvivalToolkit/gizmos/NST_RankFilter.gizmo) | Default | 10 | 0 | Match | Unchanged. |
| [NST_RayDeepAO.gizmo](../NukeSurvivalToolkit/gizmos/NST_RayDeepAO.gizmo) | Default | 25 | 5 | Graph only | Unchanged. |
| [NST_Reconcile3DFast.gizmo](../NukeSurvivalToolkit/gizmos/NST_Reconcile3DFast.gizmo) | Default | 5 | 4 | Graph only | 1.0 → 1.1. Open the author link with Python 3 webbrowser. |
| [NST_Relight_bb.gizmo](../NukeSurvivalToolkit/gizmos/NST_Relight_bb.gizmo) | Default | 81 | 6 | Match | Unchanged. |
| [NST_Relight_Simple.gizmo](../NukeSurvivalToolkit/gizmos/NST_Relight_Simple.gizmo) | Default | 13 | 0 | Match | Unchanged. |
| [NST_renameChannels.gizmo](../NukeSurvivalToolkit/gizmos/NST_renameChannels.gizmo) | Default | 6 | 11 | Match | Unchanged. |
| [NST_ReProject_3D.gizmo](../NukeSurvivalToolkit/gizmos/NST_ReProject_3D.gizmo) | Default | 37 | 0 | Graph only | Unchanged. |
| [NST_Rings_of_Power.gizmo](../NukeSurvivalToolkit/gizmos/NST_Rings_of_Power.gizmo) | Default | 74 | 10 | Zero | Unchanged. |
| [NST_RotateMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotateMatrix4.gizmo) | Default | 229 | 0 | Graph only | Unchanged. |
| [NST_RotateVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotateVector2.gizmo) | Default | 18 | 1 | Match | Unchanged. |
| [NST_RotateVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotateVector3.gizmo) | Default | 56 | 1 | Graph only | Unchanged. |
| [NST_RotoCentroid.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotoCentroid.gizmo) | Default | 3 | 0 | Match | Unchanged. |
| [NST_RotoPaintTransform.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotoPaintTransform.gizmo) | Default | 34 | 15 | Match | Unchanged. |
| [NST_RotoQC.gizmo](../NukeSurvivalToolkit/gizmos/NST_RotoQC.gizmo) | Default | 69 | 1 | Match | Unchanged. |
| [NST_RP_Reformat.gizmo](../NukeSurvivalToolkit/gizmos/NST_RP_Reformat.gizmo) | Default | 6 | 5 | Graph only | Unchanged. |
| [NST_ScaleMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_ScaleMatrix4.gizmo) | Default | 6 | 0 | Graph only | Unchanged. |
| [NST_SceneDepthCalculator.gizmo](../NukeSurvivalToolkit/gizmos/NST_SceneDepthCalculator.gizmo) | Default | 10 | 8 | Graph only | Unchanged. |
| [NST_ShadowMult.gizmo](../NukeSurvivalToolkit/gizmos/NST_ShadowMult.gizmo) | Default | 20 | 0 | Match | Unchanged. |
| [NST_SimpleSSS.gizmo](../NukeSurvivalToolkit/gizmos/NST_SimpleSSS.gizmo) | Default | 38 | 3 | Graph only | Unchanged. |
| [NST_SkyMatte.gizmo](../NukeSurvivalToolkit/gizmos/NST_SkyMatte.gizmo) | Default | 1041 | 3 | Graph only | Unchanged. |
| [NST_SliceTool.gizmo](../NukeSurvivalToolkit/gizmos/NST_SliceTool.gizmo) | Default | 26 | 0 | Match | Unchanged. |
| [NST_Sparky.gizmo](../NukeSurvivalToolkit/gizmos/NST_Sparky.gizmo) | Default | 42 | 2 | Graph only | Unchanged. |
| [NST_Spill_Correct.gizmo](../NukeSurvivalToolkit/gizmos/NST_Spill_Correct.gizmo) | Default | 113 | 1 | Match | Unchanged. |
| [NST_SpotFlare.gizmo](../NukeSurvivalToolkit/gizmos/NST_SpotFlare.gizmo) | Default | 66 | 1 | Match | Unchanged. |
| [NST_SpotLight.gizmo](../NukeSurvivalToolkit/gizmos/NST_SpotLight.gizmo) | Default | 49 | 8 | Zero | Unchanged. |
| [NST_SSMesh.gizmo](../NukeSurvivalToolkit/gizmos/NST_SSMesh.gizmo) | Default | 75 | 16 | Graph only | Unchanged. |
| [NST_STmapInverse.gizmo](../NukeSurvivalToolkit/gizmos/NST_STmapInverse.gizmo) | Default | 16 | 0 | Graph only | Unchanged. |
| [NST_STMapToVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_STMapToVector2.gizmo) | Default | 6 | 0 | Match | Unchanged. |
| [NST_streamCart.gizmo](../NukeSurvivalToolkit/gizmos/NST_streamCart.gizmo) | Default | 9 | 5 | Match | Unchanged. |
| [NST_Suppress_RGBCMY.gizmo](../NukeSurvivalToolkit/gizmos/NST_Suppress_RGBCMY.gizmo) | Default | 51 | 1 | Match | Unchanged. |
| [NST_Symmetry.gizmo](../NukeSurvivalToolkit/gizmos/NST_Symmetry.gizmo) | Default | 13 | 2 | Match | Unchanged. |
| [NST_TimeMachine.gizmo](../NukeSurvivalToolkit/gizmos/NST_TimeMachine.gizmo) | Default | 7 | 1 | Match | Unchanged. |
| [NST_TProject.gizmo](../NukeSurvivalToolkit/gizmos/NST_TProject.gizmo) | Default | 10 | 4 | Zero | Unchanged. |
| [NST_TProject2.gizmo](../NukeSurvivalToolkit/gizmos/NST_TProject2.gizmo) | Default | 11 | 5 | Match | Unchanged. |
| [NST_TransformCutOut.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformCutOut.gizmo) | Default | 42 | 26 | Match | Unchanged. |
| [NST_TransformMatrix.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformMatrix.gizmo) | Default | 5 | 3 | Graph only | Unchanged. |
| [NST_TransformMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformMatrix4.gizmo) | Default | 24 | 0 | Graph only | Unchanged. |
| [NST_TransformMix.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformMix.gizmo) | Default | 8 | 3 | Match | Limit UI work to mode and linked Transform changes. Supply the two Transform names before evaluating Dissolve. |
| [NST_TransformVector2.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformVector2.gizmo) | Default | 5 | 0 | Match | Unchanged. |
| [NST_TransformVector3.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransformVector3.gizmo) | Default | 21 | 0 | Graph only | Unchanged. |
| [NST_TranslateMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_TranslateMatrix4.gizmo) | Default | 6 | 0 | Graph only | Unchanged. |
| [NST_TransposeMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_TransposeMatrix4.gizmo) | Default | 17 | 0 | Graph only | Unchanged. |
| [NST_Unify3DCoordinate.gizmo](../NukeSurvivalToolkit/gizmos/NST_Unify3DCoordinate.gizmo) | Default | 14 | 9 | Graph only | Unchanged. |
| [NST_UV_Map.gizmo](../NukeSurvivalToolkit/gizmos/NST_UV_Map.gizmo) | Default | 10 | 0 | Match | Unchanged. |
| [NST_UV_Mapper.gizmo](../NukeSurvivalToolkit/gizmos/NST_UV_Mapper.gizmo) | Default | 112 | 13 | Graph only | Unchanged. |
| [NST_UVEditor.gizmo](../NukeSurvivalToolkit/gizmos/NST_UVEditor.gizmo) | Default | 57 | 7 | Graph only | Unchanged. |
| [NST_Vector2ToSTMap.gizmo](../NukeSurvivalToolkit/gizmos/NST_Vector2ToSTMap.gizmo) | Default | 6 | 0 | Match | Unchanged. |
| [NST_vector3DMathExpression.gizmo](../NukeSurvivalToolkit/gizmos/NST_vector3DMathExpression.gizmo) | Default | 1 | 0 | Graph only | Unchanged. |
| [NST_Vector3ToMatrix4.gizmo](../NukeSurvivalToolkit/gizmos/NST_Vector3ToMatrix4.gizmo) | Default | 119 | 1 | Graph only | Unchanged. |
| [NST_VectorExtendEdge.gizmo](../NukeSurvivalToolkit/gizmos/NST_VectorExtendEdge.gizmo) | Default | 256 | 0 | Graph only | Unchanged. |
| [NST_Vectors_Direction.gizmo](../NukeSurvivalToolkit/gizmos/NST_Vectors_Direction.gizmo) | Default | 9 | 0 | Match | Unchanged. |
| [NST_Vectors_to_Degrees.gizmo](../NukeSurvivalToolkit/gizmos/NST_Vectors_to_Degrees.gizmo) | Default | 11 | 0 | Match | Unchanged. |
| [NST_VectorTracker.gizmo](../NukeSurvivalToolkit/gizmos/NST_VectorTracker.gizmo) | Default | 4 | 10 | Match | 1.0 → 1.1. Parse signed frame ranges and pass integer progress. Preserve sparse keys, static axes and baked expressions when exporting Tracker4 rows. |
| [NST_viewer_render.gizmo](../NukeSurvivalToolkit/gizmos/NST_viewer_render.gizmo) | Default | 2 | 2 | Graph only | 1.0 → 1.1. Refresh the frame controls only in the GUI when the frame mode changes or the panel opens. |
| [NST_VoronoiGradient.gizmo](../NukeSurvivalToolkit/gizmos/NST_VoronoiGradient.gizmo) | Default | 79 | 3 | Match | 2.7 → 2.8. Skip the gradient callback when Nuke has detached the node. |
| [NST_WaterLens.gizmo](../NukeSurvivalToolkit/gizmos/NST_WaterLens.gizmo) | Default | 56 | 4 | Match | Unchanged. |
| [NST_waterSchmutz.gizmo](../NukeSurvivalToolkit/gizmos/NST_waterSchmutz.gizmo) | Default | 29 | 16 | Graph only | 1.5 → 1.6. Open the author link with Python 3 webbrowser. |
| [NST_waveCustom.gizmo](../NukeSurvivalToolkit/gizmos/NST_waveCustom.gizmo) | Default | 2 | 0 | Graph only | Unchanged. |
| [NST_waveGrade.gizmo](../NukeSurvivalToolkit/gizmos/NST_waveGrade.gizmo) | Default | 6 | 1 | Match | Unchanged. |
| [NST_WaveletBlur.gizmo](../NukeSurvivalToolkit/gizmos/NST_WaveletBlur.gizmo) | Default | 36 | 0 | Match | Unchanged. |
| [NST_waveMaker.gizmo](../NukeSurvivalToolkit/gizmos/NST_waveMaker.gizmo) | Default | 2 | 2 | Graph only | Unchanged. |
| [NST_waveMerge.gizmo](../NukeSurvivalToolkit/gizmos/NST_waveMerge.gizmo) | Default | 10 | 2 | Match | Unchanged. |
| [NST_waveRetime.gizmo](../NukeSurvivalToolkit/gizmos/NST_waveRetime.gizmo) | Default | 6 | 6 | Match | 1.0 → 1.1. Guard before and after control access during node initialization and teardown. |
| [NST_WhiteBalance.gizmo](../NukeSurvivalToolkit/gizmos/NST_WhiteBalance.gizmo) | Default | 5 | 1 | Match | Unchanged. |
| [NST_WhiteSoftClip.gizmo](../NukeSurvivalToolkit/gizmos/NST_WhiteSoftClip.gizmo) | Default | 122 | 2 | Match | 05 → 06. Guard black-control updates during initialization and graph cleanup. |
| [NST_X_Aton_Volumetrics.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Aton_Volumetrics.gizmo) | Default | 43 | 4 | Match | 1.1 → 1.2. Enforce control limits on relevant edits without touching unrelated knobs. |
| [NST_X_Denoise.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Denoise.gizmo) | Default | 203 | 3 | Graph only | Unchanged. |
| [NST_X_Distort.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Distort.gizmo) | Default | 34 | 3 | Match | 4.1 → 4.2. Avoid reading mask inputs from a detached node. |
| [NST_X_Sharpen.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Sharpen.gizmo) | Default | 21 | 3 | Match | Unchanged. |
| [NST_X_Soften.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Soften.gizmo) | Default | 17 | 3 | Match | Unchanged. |
| [NST_X_Tesla.gizmo](../NukeSurvivalToolkit/gizmos/NST_X_Tesla.gizmo) | Default | 111 | 3 | Match | Unchanged. |
| [NST_Z2N.gizmo](../NukeSurvivalToolkit/gizmos/NST_Z2N.gizmo) | Default | 26 | 6 | Graph only | Unchanged. |
| [NST_Z2P.gizmo](../NukeSurvivalToolkit/gizmos/NST_Z2P.gizmo) | Default | 29 | 6 | Graph only | Unchanged. |
| [NST_ZeroAxis.gizmo](../NukeSurvivalToolkit/gizmos/NST_ZeroAxis.gizmo) | Default | 6 | 0 | Graph only | Unchanged. |

## Scripts and presets (65)

| File | Menu | Nodes | Python | Pixels | Changes and requirements |
| --- | --- | ---: | ---: | --- | --- |
| [abs.nk](../NukeSurvivalToolkit/nk_files/abs.nk) | Optional | 5 | 0 | Graph only | Unchanged. |
| [alpha_binary.nk](../NukeSurvivalToolkit/nk_files/alpha_binary.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [alpha_comparison.nk](../NukeSurvivalToolkit/nk_files/alpha_comparison.nk) | Optional | 4 | 0 | Graph only | Unchanged. |
| [alpha_exists.nk](../NukeSurvivalToolkit/nk_files/alpha_exists.nk) | Optional | 3 | 0 | Graph only | Unchanged. |
| [alpha_sum.nk](../NukeSurvivalToolkit/nk_files/alpha_sum.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [bricks.nk](../NukeSurvivalToolkit/nk_files/bricks.nk) | Optional | 4 | 0 | Graph only | Unchanged. |
| [C4x4.nk](../NukeSurvivalToolkit/nk_files/C4x4.nk) | Optional | 6 | 0 | Graph only | Unchanged. |
| [check_nan_inf.nk](../NukeSurvivalToolkit/nk_files/check_nan_inf.nk) | Optional | 6 | 0 | Graph only | Unchanged. |
| [check_negative.nk](../NukeSurvivalToolkit/nk_files/check_negative.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [circles.nk](../NukeSurvivalToolkit/nk_files/circles.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [circles_user.nk](../NukeSurvivalToolkit/nk_files/circles_user.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [coordinates.nk](../NukeSurvivalToolkit/nk_files/coordinates.nk) | Optional | 7 | 0 | Graph only | Unchanged. |
| [create_inf.nk](../NukeSurvivalToolkit/nk_files/create_inf.nk) | Optional | 2 | 12 | Graph only | Unchanged. |
| [create_nan.nk](../NukeSurvivalToolkit/nk_files/create_nan.nk) | Optional | 2 | 12 | Graph only | Unchanged. |
| [deepThickness.nk](../NukeSurvivalToolkit/nk_files/deepThickness.nk) | Default | 1 | 0 | Match | Unchanged. |
| [deepToDepth.nk](../NukeSurvivalToolkit/nk_files/deepToDepth.nk) | Optional | 3 | 0 | Graph only | Unchanged. |
| [depth_normalize.nk](../NukeSurvivalToolkit/nk_files/depth_normalize.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [despill_blue.nk](../NukeSurvivalToolkit/nk_files/despill_blue.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [despill_blue_list.nk](../NukeSurvivalToolkit/nk_files/despill_blue_list.nk) | Optional | 7 | 0 | Graph only | Unchanged. |
| [despill_green.nk](../NukeSurvivalToolkit/nk_files/despill_green.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [despill_green_list.nk](../NukeSurvivalToolkit/nk_files/despill_green_list.nk) | Optional | 7 | 0 | Graph only | Unchanged. |
| [differenceKey.nk](../NukeSurvivalToolkit/nk_files/differenceKey.nk) | Optional | 7 | 0 | Match | Unchanged. |
| [fBm.nk](../NukeSurvivalToolkit/nk_files/fBm.nk) | File | 5 | 0 | Graph only | Unchanged. |
| [gradient_horizontal.nk](../NukeSurvivalToolkit/nk_files/gradient_horizontal.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [gradient_horizontal_invert.nk](../NukeSurvivalToolkit/nk_files/gradient_horizontal_invert.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [gradient_vertical.nk](../NukeSurvivalToolkit/nk_files/gradient_vertical.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [gradient_vertical_invert.nk](../NukeSurvivalToolkit/nk_files/gradient_vertical_invert.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [GradientCorner.nk](../NukeSurvivalToolkit/nk_files/GradientCorner.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [IBKGizmo_Expression.nk](../NukeSurvivalToolkit/nk_files/IBKGizmo_Expression.nk) | Optional | 3 | 0 | Graph only | Unchanged. |
| [keying.nk](../NukeSurvivalToolkit/nk_files/keying.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [kill_inf.nk](../NukeSurvivalToolkit/nk_files/kill_inf.nk) | Optional | 3 | 12 | Graph only | Unchanged. |
| [kill_nan.nk](../NukeSurvivalToolkit/nk_files/kill_nan.nk) | Optional | 3 | 12 | Graph only | Unchanged. |
| [Lines_Horizontal.nk](../NukeSurvivalToolkit/nk_files/Lines_Horizontal.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Lines_Horizontal_Animated.nk](../NukeSurvivalToolkit/nk_files/Lines_Horizontal_Animated.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Lines_Vertical.nk](../NukeSurvivalToolkit/nk_files/Lines_Vertical.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Lines_Vertical_Animated.nk](../NukeSurvivalToolkit/nk_files/Lines_Vertical_Animated.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Noise.nk](../NukeSurvivalToolkit/nk_files/Noise.nk) | File | 1 | 0 | Match | Unchanged. |
| [normalPass_relight.nk](../NukeSurvivalToolkit/nk_files/normalPass_relight.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [NST_AdvancedKeyingTemplate.nk](../NukeSurvivalToolkit/nk_files/NST_AdvancedKeyingTemplate.nk) | Default | 761 | 21 | Graph only | Guard the embedded BlacksMatch control update. |
| [NST_AdvancedKeyingTemplate_Stamps.nk](../NukeSurvivalToolkit/nk_files/NST_AdvancedKeyingTemplate_Stamps.nk) | Default | 840 | 187 | Graph only | apDespill 2.0 → 2.1. Guard BlacksMatch, handle missing optional Stamps integration and fix both image-based limit paths. |
| [NST_LightSwitchPuppet.nk](../NukeSurvivalToolkit/nk_files/NST_LightSwitchPuppet.nk) | Default | 93 | 12 | Graph only | Unchanged. |
| [NST_Noise4D.nk](../NukeSurvivalToolkit/nk_files/NST_Noise4D.nk) | Default | 1 | 0 | Match | Unchanged. |
| [NST_ParticleLights_ExampleScript.nk](../NukeSurvivalToolkit/nk_files/NST_ParticleLights_ExampleScript.nk) | Default | 158 | 0 | Graph only | Declare the P and N channels when pasting in a clean script. |
| [NST_SparkyExampleScene.nk](../NukeSurvivalToolkit/nk_files/NST_SparkyExampleScene.nk) | Default | 117 | 16 | Graph only | Unchanged. |
| [NST_SSMesh_demo.nk](../NukeSurvivalToolkit/nk_files/NST_SSMesh_demo.nk) | Default | 966 | 140 | Graph only | Unchanged. |
| [NST_STMap_Keying_Setup.nk](../NukeSurvivalToolkit/nk_files/NST_STMap_Keying_Setup.nk) | Default | 14 | 12 | Graph only | Unchanged. |
| [NST_UVEditor_demo_clean.nk](../NukeSurvivalToolkit/nk_files/NST_UVEditor_demo_clean.nk) | Default | 320 | 48 | Graph only | Unchanged. Seven ReadGeo nodes need the external file `Trex_UVtile_skin.abc`. Relink it to preview the demo. |
| [NST_WaterLens_sampleScript.nk](../NukeSurvivalToolkit/nk_files/NST_WaterLens_sampleScript.nk) | Default | 1087 | 281 | Graph only | Unchanged. |
| [NST_X_Aton_Examples.nk](../NukeSurvivalToolkit/nk_files/NST_X_Aton_Examples.nk) | Default | 310 | 16 | Graph only | Remove a Windows-only Impact font path and an obsolete maxGPUMemory setting that blocked pasting. Text uses the local default font. |
| [points.nk](../NukeSurvivalToolkit/nk_files/points.nk) | Optional | 10 | 0 | Graph only | Unchanged. |
| [points_advanced.nk](../NukeSurvivalToolkit/nk_files/points_advanced.nk) | Optional | 13 | 0 | Graph only | Unchanged. |
| [radial.nk](../NukeSurvivalToolkit/nk_files/radial.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [radial_gradient.nk](../NukeSurvivalToolkit/nk_files/radial_gradient.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [radial_rays.nk](../NukeSurvivalToolkit/nk_files/radial_rays.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Random_colors.nk](../NukeSurvivalToolkit/nk_files/Random_colors.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Random_every_frame.nk](../NukeSurvivalToolkit/nk_files/Random_every_frame.nk) | Optional | 1 | 0 | Random | Unchanged. |
| [Random_every_pixel.nk](../NukeSurvivalToolkit/nk_files/Random_every_pixel.nk) | Optional | 1 | 0 | Random | Unchanged. |
| [STMap_invert.nk](../NukeSurvivalToolkit/nk_files/STMap_invert.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [transform.nk](../NukeSurvivalToolkit/nk_files/transform.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [transform_advanced.nk](../NukeSurvivalToolkit/nk_files/transform_advanced.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Trunc.nk](../NukeSurvivalToolkit/nk_files/Trunc.nk) | Optional | 2 | 0 | Graph only | Unchanged. |
| [turbulence.nk](../NukeSurvivalToolkit/nk_files/turbulence.nk) | File | 5 | 0 | Graph only | Unchanged. |
| [twist.nk](../NukeSurvivalToolkit/nk_files/twist.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [UV_to_Vector.nk](../NukeSurvivalToolkit/nk_files/UV_to_Vector.nk) | Optional | 1 | 0 | Match | Unchanged. |
| [Vector_to_UV.nk](../NukeSurvivalToolkit/nk_files/Vector_to_UV.nk) | Optional | 1 | 0 | Match | Unchanged. |
