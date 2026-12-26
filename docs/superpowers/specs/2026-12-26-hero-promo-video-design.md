# Hero promo video design

## Intent

Present the supplied Stedra promo video with context, remove its redundant caption, and start playback when it reaches the center of the viewport without losing the existing interactive run demo.

## Goals and non-goals

- Place the video after the coding-engine strip and before the workflow section.
- Introduce it with a short heading and one sentence of context above the player.
- Remove the generic "Stedra hero promo video." caption.
- Start playback muted when the video enters a 10%-of-viewport-height band centered vertically in the viewport; pause when it leaves that band or the page becomes hidden.
- Respect `prefers-reduced-motion: reduce` by disabling automatic playback while keeping the native controls available.
- Keep the interactive run demo in the hero.
- Keep native video controls and `preload="none"` so the 11 MB file is not fetched until needed.
- Show a poster generated from the supplied video's opening frame until playback starts.
- Keep the source video and derived poster in `marketing/videos/produced/`; include both under `assets/` in the generated Pages artifact.
- Do not replace the hero copy or interactive demo, create alternate video encodings, or generate captions.
- Do not autoplay with sound or loop the video.

## Approaches

- **Below the coding-engine strip (chosen):** keeps the hero and interactive demo together, then introduces the promo before the workflow.
- **Inline in the hero:** makes the promo more immediate but lengthens the hero and pushes the engine strip lower.
- **Heading and sentence above the player (chosen):** gives the video its own context without turning it into another hero or adding a long block of copy.
- **Caption only:** lighter, but leaves the section feeling like a standalone player.
- **Muted center-triggered playback (chosen):** starts only when the video reaches the screen center and pauses when it leaves, while controls let visitors pause or unmute.
- **Play when visible and continue off-screen:** simpler but spends data and plays motion when the visitor has scrolled away.
- **Click-to-play only:** least surprising, but does not meet the requested scroll-triggered playback.

## Constraints and decisions

- Use the approved intro copy: heading "See Stedra in action." and sentence "Watch how Stedra keeps people in control while coding agents turn clear intent into changes checked against your spec."
- Start muted because browsers commonly block sound-on autoplay. Keep native controls so visitors can unmute or pause manually.
- Define "center" as the central 10% of viewport height to avoid a brittle single-pixel trigger. Pause playback when the video exits that band or the document is hidden; disable automatic playback when reduced motion is requested.
- If the browser rejects automatic playback, keep controls available and present a short accessible prompt to start manually.
- The source is a 1920×1080, 62-second MP4 with AAC audio. No caption sidecar was supplied; the user chose to publish without captions.
- The static-site builder copies `assets/` into its output, so it must also copy this source video to the output's `assets/` directory.
- Keep source and build code in this repository's `main`; publish only the generated static artifact to `mfgaspar/stedra`'s `pages` branch. Run tests and build before publishing, then verify the branch artifact and Pages deployment.
- Preserve unrelated worktree changes and do not force-push.

## Left to the builder

Use a dedicated homepage script to observe the video's position and control muted playback. Keep a user-triggered pause from restarting until the video leaves and re-enters the center band. Show the manual-play prompt only when automatic playback is rejected. Preserve inline mobile playback and the existing responsive 16:9 player. Test the enter, leave, reduced-motion, hidden-page, and rejected-playback cases, and keep the generated media byte-identical to its sources.
