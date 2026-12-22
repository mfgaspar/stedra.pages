# Video production readiness

**Checked:** 2026-12-22  
**Capture decision: BLOCKED.** The API and dashboard have been verified by the user, but the exact integrated-browser Projects · Stedra page still reports `visibilityState: hidden`, despite the user twice confirming it was visible. Do not capture or create audio until that page actually reports visible.

## Demo and evidence

- **Demo startup evidence:** Per the user's current verification, the documented demo scripts started the API successfully on `127.0.0.1:8765`; `GET /health` returned `{"status":"ok","version":"0.1.1","active_runs":[]}`. The Vite app at `127.0.0.1:5173` connected after the user added that API in the UI. Do not start or stop either server as part of this follow-up.
- **Dashboard evidence:** The user verified the dashboard displayed three local projects and 13 action-needed items. The exact integrated-browser **Projects · Stedra** page nevertheless reports `visibilityState: hidden`, even after the user twice confirmed it was visible. Thus the service data is available, but the capture page's visibility is not verified.
- **Seeded/placeholder caveats:** `billing-engine-v2` and `payments-api` work items and scripted run reports are sample data. Completed-item test matrices are placeholders, not actual test results. Do not present sample items, scripted reports, or placeholder matrices as live production evidence or independent quality verification.
- **Workflow verification:** No work item was started and no repository code was changed during the user's current demo verification. The detailed intention/review/run-step sequence has not been captured or verified for production footage.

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
- Installed Kdenlive 25.12.0 in `/Applications/kdenlive.app` from the official KDE archived disk image. The image passed `hdiutil verify`; the app bundle reports version 25.12 and passed `codesign --verify --deep --strict`. The current Homebrew 26.12.0 download was corrupt and could not be mounted, so the archived release was used instead. Kdenlive has not yet been launched or tested.
- No audio or video was generated. Next: launch Kdenlive, confirm it opens, and test a short edit/export before producing the promo or series.

## Gate and factual boundaries

Capture remains blocked until the integrated-browser **Projects · Stedra** page actually reports `visibilityState: visible`. The user action needed to unblock it is to make that page genuinely visible in the integrated browser and confirm the page reports visible. Do not infer visibility from the user's confirmation alone. No servers should be started or stopped for this check. Script writing can continue independently; once capture resumes, label sample items and scripted reports as illustrative and placeholder matrices as non-test data.
