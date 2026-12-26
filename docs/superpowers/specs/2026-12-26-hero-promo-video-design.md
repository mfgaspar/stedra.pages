# Hero promo video design

## Intent

Add the supplied Stedra promo video to the homepage so visitors can watch it without losing the existing interactive run demo.

## Goals and non-goals

- Place the video after the coding-engine strip and before the workflow section.
- Keep the interactive run demo in the hero.
- Use native video controls, do not autoplay, and set `preload="none"` so the 11 MB file is not fetched until requested.
- Show a poster generated from the supplied video's opening frame until playback starts.
- Keep the source video and derived poster in `marketing/videos/produced/`; include both under `assets/` in the generated Pages artifact.
- Do not replace the hero copy or interactive demo, create alternate video encodings, or generate captions.

## Approaches

- **Below the coding-engine strip (chosen):** keeps the hero and interactive demo together, then introduces the promo before the workflow.
- **Inline in the hero:** makes the promo more immediate but lengthens the hero and pushes the engine strip lower.

## Constraints and decisions

- The source is a 1920×1080, 62-second MP4 with AAC audio. No caption sidecar was supplied; the user chose to publish without captions.
- The static-site builder copies `assets/` into its output, so it must also copy this source video to the output's `assets/` directory.
- Keep source and build code in this repository's `main`; publish only the generated static artifact to `mfgaspar/stedra`'s `pages` branch. Run tests and build before publishing, then verify the branch artifact and Pages deployment.
- Preserve unrelated worktree changes and do not force-push.

## Left to the builder

Use a responsive 16:9 player with visible native controls and inline mobile playback. Extract a JPEG poster from the MP4's opening frame, copy the video and poster into generated assets, and test both copies plus the homepage player markup and paths.
