# Borg Asyut — private release workflow

Developer: Mohamad El Hussein — محمد الحسين.
Game Creator, Game Designer, Programmer, Creative Director & Producer.

Use a clean Git/LFS checkout and the installed Unity 6000.3.2f1 with its matching Web Build Support and existing Windows support. Python 3.11+ is required for automated packaging. No editor upgrade is required for local review exports. This editor predates security fixes linked in [platform requirements](PLATFORM_REQUIREMENTS.md); its outputs are private review candidates only.

With Unity closed, run Tools/build_store.ps1 in PowerShell, selecting -Target Both (or -Target Web for the browser only); the script finds the installed editor or accepts -Unity with its actual executable path. The script validates Git/LFS cleanliness, runs packaging tests and Unity EditMode/PlayMode with XML reports, builds requested targets and creates ZIPs/checksums under timestamped Artifacts/Store-* directories. Missing support or failed checks stop the workflow. Actual editor version is recorded from the executable.

For existing fresh players:

```
python Tools/package_store.py windows Builds/Store/Windows Artifacts/Borg_Asyut_Windows.zip
python Tools/package_store.py web Builds/Store/Web Artifacts/Borg_Asyut_Web.zip
```

Windows requires Borg Asyut.exe, matching Borg Asyut_Data and UnityPlayer.dll. Web requires root index.html and complete Build components. Notices are included; debug symbols/logs excluded. Fixture packaging tests are not player tests.

Before upload review [verification](VERIFICATION.md), [rights/privacy](RIGHTS_PRIVACY_REVIEW.md) and [launch gate](LAUNCH_GATE.md). Preview Web over HTTP and on the actual portal; verify audio unlock, focus, Escape, restart, fullscreen, persistence, download size, memory and console errors. Generic WebGL is not proof of Poki integration or mobile support.

The academic PDF was removed from the old GitHub Release on 2026-11-28 after a checksum-verified private backup. Its playable Windows ZIP was retained. No new public release or storefront listing is approved.

## Installed-editor export and package checks

The export script now resolves the editor from ProjectVersion.txt by default and refuses a mismatched executable; the Unity build method separately checks Application.unityVersion. Use the existing pinned editor and matching installed modules. Legacy review archives have a REVIEW_CANDIDATE suffix. A web export generates WEB_PORTAL_REPORT.json; size checks are conservative and do not constitute approval, network measurement or browser QA. For itch.io check extracted ZIP limits; for CrazyGames Basic without SDK check total extracted payload <= 50 MB. An oversized CrazyGames package can still be a valid itch.io package. Do not confuse ZIP compression with network transfer.

WebGL touch controls are experimental: verify real Android/iOS landscape and tablet devices, simultaneous movement + jump, release/cancel, pausing, rotation, text and audio. Until that succeeds, list desktop only. No SDK, account acceptance, publication or fee is implied.

The optional English UI is selected on the main menu and stored locally. Check both languages on the final players, including Arabic shaping, English text fit, switching, restart and score persistence. The original Arabic branding and voices remain unchanged.

## Actual browser smoke after Web export (Windows)

Install Node.js 22, Chrome, Edge, and Firefox. Use a temporary tools directory to avoid adding dependencies to the Unity project. Open a PowerShell window in the repository and serve the Web build folder over HTTP (replace the timestamp):

```powershell
python -m http.server 8765 --bind 127.0.0.1 --directory Builds/Store-YYYYMMDD-HHMMSS/Web
```

In another PowerShell window at the repository root:

```powershell
$repo = (Get-Location).Path
$qa = Join-Path $env:TEMP 'borg-browser-qa'
New-Item -ItemType Directory -Force $qa | Out-Null
Copy-Item Tools/browser_smoke.cjs $qa
Push-Location $qa
try {
    npm install --no-save playwright
    npx playwright install firefox
    node browser_smoke.cjs http://127.0.0.1:8765/ (Join-Path $repo 'Artifacts/browser-smoke')
} finally { Pop-Location }
```

Review screenshots and results.json. This script checks loading/resource errors and sends keyboard input, but does not assert scene state, audio, physics, score persistence, mobile behavior or portal approval. Missing browsers are failures, not skips. Close the HTTP server after testing.
