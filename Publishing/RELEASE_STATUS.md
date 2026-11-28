# Borg Asyut — release status

Developer: Mohamad El Hussein — محمد الحسين  
Game Creator, Game Designer, Programmer, Creative Director & Producer.

Main is the independent-game source branch. Public launch is not approved. The previous playable release remains available until a tested replacement is approved.

## Implemented source preparation
- Official Borg Asyut identity and creator credits; original owner logo retained.
- Release-readiness branch pinned to the owner's installed 6000.3.2f1 for private exports; TMP single-line labels use textWrappingMode. Public release remains gated on the reviewed security fixes.
- Existing Windows/Web packaging, credits, third-party notices, bilingual store copy, rights/privacy review and platform notes retained.
- GitHub-hosted source checks and publishing-media preparation; no workstation operations, Unity activation secrets, paid machines or automatic publishing.
- Publishing_Ready artifact has separate itch.io, Game_Jolt and CrazyGames folders. Original logo, historical screenshots, attributed trailer, rights notes and media hashes are included. Builds are not fabricated or included before successful export and QA.

## Evidence and remaining launch gates
The workflow log for each commit is the authority for source validation, packaging tests and pure gameplay logic checks. These do not compile Unity or test a player.

Historical local results belong to the earlier editor and commit, not this updated source. Unity Build Automation build 1 failed compilation on an unintended 6000.6 editor. Build 2 used 6000.3.29f1 and older commit 95e8841, then crashed in the cloud D3D12 device during tests. It is not a passing suite or final build. The cancelled Build Automation setup is not restarted by this workflow.

Before official publication:
1. Compile and test this exact source with a supported patched Unity editor after private review; retain EditMode/PlayMode XML including skips and failures.
2. Build Windows x64 and WebGL; run actual clean-machine and browser QA for controls, Arabic UI, four stages, audio, score persistence and performance. Check final ZIP integrity and hashes.
3. Measure WebGL download, memory and portal limits; replace historical media with captures from the approved final players.
4. Complete asset commercial/promotional permission evidence, voice listening review, support/privacy contact, network audit and platform content questionnaires. Do not invent an age certificate or promise old-score migration.
5. Obtain owner approval before public release, storefront publication, paid services or commercial terms.

See [launch gate](LAUNCH_GATE.md), [rights/privacy](RIGHTS_PRIVACY_REVIEW.md), [platform requirements](PLATFORM_REQUIREMENTS.md) and [store copy](STORE_COPY.md).
