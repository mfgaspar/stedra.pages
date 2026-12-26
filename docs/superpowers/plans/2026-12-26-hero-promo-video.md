# Hero Promo Video Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add the supplied promo video to the homepage hero and publish the generated site to GitHub Pages.

**Architecture:** Keep the MP4 source in `marketing/videos/produced/`, copy it into the generated `assets/` directory during the existing Python build, and embed it as a responsive native video player before the existing interactive run demo. Preserve the demo and use click-to-play controls with no eager media preload.

**Tech Stack:** Static HTML/CSS, Python 3 site builder and `unittest`, GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-26-hero-promo-video-design.md`

## Global Constraints

- Use native video controls, do not autoplay, and set `preload="none"` so the 11 MB file is not fetched until requested.
- Show a poster generated from the supplied video's opening frame until playback starts.
- Keep source and build code in this repository's `main`; publish only the generated static artifact to `mfgaspar/stedra`'s `pages` branch. Run tests and build before publishing, then verify the branch artifact and Pages deployment.
- Preserve unrelated worktree changes and do not force-push.

## Review Focus

- Build output omits or changes the source MP4 — `test_build_copies_promo_video_to_assets` compares the generated asset bytes with the source.
- Build output omits or changes the opening-frame poster — `test_build_copies_promo_poster_to_assets` compares the generated poster bytes with its source.
- Video placement leaves the interactive demo in the hero and follows the engine strip — `test_homepage_video_follows_engines_section` checks the order.
- Video begins or downloads before a visitor asks — `test_homepage_video_is_click_to_play` checks controls, `preload="none"`, and absence of autoplay.
- Native controls lack an accessible name — `test_homepage_video_has_accessible_name` checks the player label and controls.
- The poster is unavailable or doesn't hold the video's aspect ratio — `test_homepage_video_has_poster` checks its published URL; `test_homepage_video_declares_intrinsic_dimensions` checks 1920×1080 dimensions and the responsive CSS rule.

---

### Task 1: Add and test the hero promo video

**Files:**
- Modify: `scripts/build_pages.py` — copy the supplied MP4 into the generated `assets/` directory.
- Modify: `index.html` — place the labeled video player and opening-frame poster after the coding-engine strip and before the workflow section.
- Modify: `styles.css` — style a responsive 16:9 player consistent with the existing hero.
- Create: `marketing/videos/produced/stedra_hero_promo_poster.jpg` — poster extracted from the MP4 opening frame.
- Create: `tests/test_build_pages.py` — exercise the real build function with docs rendering mocked and assert byte-for-byte video and poster copying.
- Modify: `tests/test_pages.py` — assert player placement, controls, accessible name, poster path, no autoplay, no preload, and intrinsic dimensions.
- Include: `marketing/videos/produced/stedra_hero_promo_1080p.mp4` — already supplied in the worktree.

**Interfaces:**
- Consumes: `build_pages.build(base_url: str, output: Path, docs_source: Path, docs_ref: str)`.
- Produces: Generated player source `./assets/stedra_hero_promo_1080p.mp4` with poster `./assets/stedra_hero_promo_poster.jpg`; both files are copied to generated `assets/`.

- [x] **Step 1: Generate the poster from the MP4 opening frame.** Save an optimized JPEG as `marketing/videos/produced/stedra_hero_promo_poster.jpg`.
- [x] **Step 2: Write failing build and homepage tests.** Add `test_build_copies_promo_video_to_assets`, `test_build_copies_promo_poster_to_assets`, `test_homepage_video_follows_engines_section`, `test_homepage_video_is_click_to_play`, `test_homepage_video_has_accessible_name`, `test_homepage_video_has_poster`, and `test_homepage_video_declares_intrinsic_dimensions`.
- [x] **Step 3: Run the focused tests and confirm they fail for the missing asset copies and player.** Run `python3 -m unittest discover -s tests -p 'test_build_pages.py'` and `python3 -m unittest discover -s tests -p 'test_pages.py'`.
- [x] **Step 4: Copy the video and poster in `scripts/build_pages.py`.** After copying `assets/`, use `copy2` to place both files from `marketing/videos/produced/` into `output / "assets/"`.
- [x] **Step 5: Add the player and poster in `index.html` and responsive styling in `styles.css`.** Use native `controls`, `preload="none"`, `playsinline`, `aria-label="Stedra promo video"`, `poster="./assets/stedra_hero_promo_poster.jpg"`, and `width="1920"` / `height="1080"`; do not add autoplay or an unsupplied caption track. Keep the player after the coding-engine strip and before the workflow.
- [x] **Step 6: Run focused tests and then the complete site tests.** Run both focused commands from Step 3, then `python3 -m unittest discover -s tests`; all must pass.

### Task 2: Build, commit, publish, and verify

**Files:**
- Include: `docs/superpowers/specs/2026-12-26-hero-promo-video-design.md` and this plan.
- Include: Task 1 source, tests, and supplied MP4; do not stage the pre-existing `.gitignore` edit.
- Publish: generated static files only, at the root of `mfgaspar/stedra`'s `pages` branch.

**Interfaces:**
- Consumes: Task 1's passing tests and build behavior.
- Produces: A source commit on this repository's `main`, a non-forced Pages-branch commit containing the generated site, and a successful Pages deployment.

- [x] **Step 1: Prepare the upstream documentation checkout using the sparse paths in `.github/workflows/pages.yml`.**
- [x] **Step 2: Build to a fresh output directory with `python3 scripts/build_pages.py --base-url https://mfgaspar.github.io/stedra/ --output <fresh-output> --docs-source .upstream --docs-ref "$(git -C .upstream rev-parse HEAD)"`.** Verify the generated video and poster exist and match their source files.
- [ ] **Step 3: Commit source changes on `main`.** Include the design and plan documents, source video and poster, implementation, and tests; leave the pre-existing `.gitignore` change unstaged. Include the required Copilot co-author trailer.
- [ ] **Step 4: Push the source commit to this repository's `main` and wait for its site-build workflow to pass.**
- [ ] **Step 5: Publish only the generated output tree at the root of `mfgaspar/stedra`'s `pages` branch.** Create a normal commit and push without force or history rewriting.
- [ ] **Step 6: Verify the pushed `pages` branch contains the video and poster under `assets/`, and the GitHub Pages deployment workflow completes successfully.**
