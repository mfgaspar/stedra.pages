# Video production readiness

**Checked:** 2026-12-22  
**Capture decision: GO for desktop-app footage, after a short recording/export smoke test.** The user authorized using the Stedra desktop app. Its Projects page and CB-5 review-gate details are visible and verified there. The separate integrated-browser route still returns `ERR_CONNECTION_REFUSED`; do not use or claim browser footage.

## Demo and evidence

- **Demo startup evidence:** Per the user's current verification, the documented demo scripts started the API successfully on `127.0.0.1:8765`; `GET /health` returned `{"status":"ok","version":"0.1.1","active_runs":[]}`. The Vite app at `127.0.0.1:5173` connected after the user added that API in the UI. Do not start or stop either server as part of this follow-up.
- **Dashboard evidence:** The Stedra desktop app shows three local projects and 13 action-needed items. The integrated-browser page has repeatedly reported `visibilityState: hidden`, and a fresh request returned `ERR_CONNECTION_REFUSED`; desktop app capture is the approved route instead.
- **Seeded/placeholder caveats:** `billing-engine-v2` and `payments-api` work items and scripted run reports are sample data. Completed-item test matrices are placeholders, not actual test results. Do not present sample items, scripted reports, or placeholder matrices as live production evidence or independent quality verification.
- **CB-5 evidence:** The desktop app shows seeded item CB-5 at Needs Attention, with `review-approval` paused. Its scripted review says critical or high findings remain and presents Approve & Plan / Reject (Abort). No work item was imported or changed, and no gate action was taken. Label all CB-5 footage **DEMO / ILLUSTRATIVE**.
- **Privacy/capture framing:** The CB-5 detail view exposes local repository paths and sample usage figures. Crop or cover these; do not present sample run output, changed files, or placeholder tests as real quality evidence.

## Capture, editing, and narration tools

Initial tool checks were run before installing the agent skill and without producing media:

| Check | Result |
| --- | --- |
| `command -v ffmpeg` / `command -v ffprobe` | Both unavailable |
| `command -v say` | `/usr/bin/say` |
| `say -v '?'` | Listed installed system voices, including `Albert` (`en_US`); no audio was generated and no specific voice was selected |
| `command -v afconvert` | `/usr/bin/afconvert` |
| QuickTime Player at `/System/Applications/QuickTime Player.app` | Present; recording UI not launched or tested |
| iMovie at `/Applications/iMovie.app` | Present; editing/export flow not launched or tested |
| OBS, ScreenFlow, CapCut app bundles | Not found at the checked application paths |
| `command -v screencapture` | `/usr/sbin/screencapture` (screenshot utility, not a video recorder) |

The user explicitly approved synthetic narration. `say` and `afconvert` are available; `ffmpeg` and `ffprobe` are not. QuickTime and iMovie are present but untested. No audio or video has been generated, and no specific synthetic voice has been chosen.

## Kdenlive skill and editor installation

- Installed the user-level `cli-anything-kdenlive` agent skill from `HKUDS/CLI-Anything` at `~/.agents/skills/cli-anything-kdenlive`. The catalog listed 843 installs and its security assessment showed Safe, 0 alerts, and Low risk when checked. The companion CLI package was not installed.
- Installed Kdenlive 25.12.0 in `/Applications/kdenlive.app` from the official KDE archived disk image. The image passed `hdiutil verify`; the app bundle reports version 25.12 and passed `codesign --verify --deep --strict`. The current Homebrew 26.12.0 download was corrupt and could not be mounted, so the archived release was used instead. Kdenlive launched successfully and is open with a new blank project using the default landscape HD 1920×1080, 25 fps profile. A short edit/export has not yet been tested.
- No audio or video was generated. Next: test a short desktop capture and Kdenlive edit/export before producing the promo or series. The default Kdenlive project profile is landscape HD 1920×1080 at 25 fps.

## Gate and factual boundaries

Use the visible Stedra desktop app for footage, as authorized by the user. The integrated-browser path is unavailable and is not a capture gate for this desktop workflow. Do not start or stop either demo server. Before recording, verify the QuickTime capture path and Kdenlive export with a short sample; keep CB-5 labeled as seeded/scripted demo data, avoid its decision buttons, and hide local paths and usage metrics.
