# Verification status

## Automated regression

- Edit Mode: 23 passed, zero failed.
- Play Mode: 40 passed, zero failed; 13 explicit media/review tests skipped.
- StageWidthFactorsAreContinuousAtNewBoundaries checks factor continuity around 26, 56 and 91.
- ActualCameraPressureTargetsMatchZoneFloors checks floors 25, 26, 55, 56, 90 and 91, including global pressure without a reset.
- StageIntroductionUsesMenuStyleAndAppearsOnlyAtZoneStart checks all four stage banners, fitting, timing and non-duplication.
- ActualSerializedRouteProvidesFairWidthsAndGapsAcrossZones and SeededRestStartJumpsLandOnGeneratedTargets cover generation and jump reachability.
- CameraPressureContinuesAtHighAltitude derives its fixture from the configured fourth-stage height.

## Build and preservation

Both scenes and route defaults use 0, 26, 56 and 91. Sprite GUIDs, import settings, artwork and platform collider configuration remain unchanged. PlayerController, CameraFollow, ScoreManager, GameManager, AudioManager and building code are unchanged. The Windows player builds and launches; the exact approved music is embedded and verification driver code is excluded.

## Gameplay and media

Fresh native automated gameplay covers all four stages, real jumps, landings, both wall rebounds and combos. Promotional frames are read directly from Unity rendering. The 30-second trailer, screenshots and comparison use the final stage names. The creator subsequently confirmed successful manual testing of the final version; see below.

## Final release review — 2026-11-28

Owner designates the existing Windows archive as the final distribution (v1.0.0).
Repository-level checks independently performed on source commit `5f43d4a320f0284c0f073e8279549b09e9a2093f`:

- PASS: complete tree listing; no missing or orphaned Assets metadata paths (386 Assets tree entries).
- PASS: all eight runtime C# scripts are present.
- PASS: MainMenu and Gameplay exist and are registered in EditorBuildSettings.
- PASS: Packages/manifest.json and Documentation/PackageReferences.json parse as JSON.
- PASS: relative README image/document links resolve in the repository tree.
- PASS: nine WAV voice recordings are present.

These limited checks do not validate GUID contents, serialized object references, Unity compilation, gameplay or the distributed ZIP itself. No fresh Unity test run is claimed; 23 Edit Mode and 40 Play Mode passes (13 explicit skips) above are historical results.

## Final manual acceptance — 2026-11-28

**PASS — creator-reported.** The creator personally tested the final v1.0.0 game and confirmed that everything worked correctly, with no issues reported. This is manual acceptance, not a newly executed automated Unity test suite or an independently witnessed test.

Optional regression checks for future changes: Unity Edit Mode and Play Mode Test Runner; `python Tools/validate_project.py` for source-only checks.
