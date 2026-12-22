# Free video-production platforms for Stedra

**Checked:** 2026-12-22  
**Purpose:** Choose a no-subscription workflow for the 84-second Stedra promo and seven 4–7 minute, screen-led lessons.

## Recommendation

**Best overall for the recurring series: Kdenlive + macOS screen capture + the already-approved macOS `say` narration.** It offers a local, reusable multitrack editing workflow without depending on a cloud editor or paid AI narration. Record the Stedra UI separately with QuickTime or macOS Screenshot tools, generate narration locally, and edit/export in Kdenlive. Captions can be authored or generated through Kdenlive's documented speech-recognition integrations, but validate setup and SRT export on this Mac before relying on automatic transcription.

**Easiest alternative: Clipchamp Personal Free**, if cloud speech processing is acceptable. It combines screen recording, TTS, autocaptions, and 1080p export in a simpler workflow. **Best for a more polished promo: DaVinci Resolve Free**, paired with separate capture and narration tools; it has a steeper learning curve and free automatic transcription was not verified.

The user's synthetic narration preference is approved. `say` and `afconvert` are available on this Mac; no voice has been selected, and no audio has been generated. The demo capture remains blocked until the integrated-browser page reports visible. No platform was installed and no media was made.

## Top three

| Option | What is free | Advantages for Stedra | Disadvantages / checks |
| --- | --- | --- | --- |
| **1. Kdenlive + native macOS capture/TTS** | Kdenlive is free/open source, with macOS builds and 4K export. Apple capture tools and `say`/`afconvert` are already available on the machine. | Best balance for seven repeatable lessons: reusable multitrack timelines, titles, branded lower-thirds, and a local/offline edit after downloads. No subscription or required cloud speech service in the suggested setup. Script narration can be generated locally. | Capture is a separate step. Kdenlive's speech-to-text path needs extra dependencies/models and has not been tested on this Mac; manually authored captions are a fallback. The reviewed Kdenlive pages did not explicitly confirm watermark policy, so do a short free-project export test. Editing setup is less turnkey than Clipchamp. |
| **2. Clipchamp Personal Free** | Microsoft's personal free plan includes unlimited watermark-free exports up to 1080p, free assets/effects, AI voiceovers, and subtitles. 4K, premium assets, and brand kit require a paid tier. | Easiest end-to-end option: browser-based screen recording, TTS, editable/downloadable SRT autocaptions, and 1080p output suit the screen-led format. A consistent project can be duplicated for the episode series. | Requires a Microsoft account and current Chrome/Edge. TTS and caption generation use Azure speech processing; it is not an offline-only option. Free TTS character limits vary by language, so split longer narration. Use only free assets and imported Stedra branding; do not rely on paid brand-kit features. |
| **3. DaVinci Resolve Free** | Free desktop editor; Blackmagic lists editing/finishing up to 3840×2160 at 60 fps. Studio is paid. | Strongest edit/polish option for the 84-second promo: detailed timeline, titles, compositing, and audio controls, with enough capability for a consistent series package. Local editing supports a privacy-conscious workflow. | More complex to learn. Capture and synthetic voice are separate. Blackmagic's automatic subtitle-from-audio feature is identified as Studio; use manual captions or an external caption workflow in the free version. Free-export watermark policy was not explicitly confirmed in the reviewed official pages; test a free-only export and avoid Studio-only effects. |

## Other options considered

- **iMovie:** Already installed and Apple describes it as free with 4K support, making it a reasonable simplest local editor. The official material reviewed did not establish an automated, editable SRT-caption workflow, so it is less complete for a seven-lesson series with accurate captions.
- **CapCut:** Its current official materials describe changing Pro/credit triggers for some features, including captions and premium voice options. Do not assume those AI features remain free across accounts or regions.
- **Canva:** Its pricing details could not be verified from the official page during this check. Do not choose it on an assumption that TTS, brand tools, or exports are all free.

## Suggested zero-subscription workflow

1. Use the verified local Stedra demo and record only approved, visible screens. Mark seeded/scripted examples as **DEMO / ILLUSTRATIVE**; never use placeholder test matrices as proof.
2. Generate synthetic narration locally with macOS `say`, then convert/inspect it with `afconvert`. Select and test a voice before generating the final narration; the voice itself is not yet chosen.
3. Edit in Kdenlive; create captions and thumbnails; export landscape 1920×1080 MP4s and SRTs.
4. Test one short free-only export first to verify audio, captions, font rendering, watermark status, and the target editor's export settings.
5. Use the prepared scripts/storyboards. Keep the promo at 75–90 seconds and each lesson at 4–7 minutes. Verify the public CTA destination before publication.

“Free” here means no subscription or paid editor tier for the described workflow. It excludes the user's time, storage, possible hardware requirements, YouTube account, and any optional cloud/paid assets. Current tier details can change; reconfirm at production time.

## Official sources

### Kdenlive and Apple

- [Kdenlive download](https://kdenlive.org/download/)
- [Kdenlive introduction and features](https://docs.kdenlive.org/en/getting_started/introduction.html)
- [Kdenlive subtitles](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html)
- [Kdenlive speech-to-text configuration](https://docs.kdenlive.org/en/getting_started/configure_kdenlive/configuration_plugins.html)
- [Apple: record the screen on Mac](https://support.apple.com/en-us/102618)

### Clipchamp

- [Clipchamp pricing](https://clipchamp.com/en/pricing/)
- [Supported browsers](https://support.microsoft.com/en-us/clipchamp/which-web-browsers-does-clipchamp-support)
- [Screen recorder](https://clipchamp.com/en/screen-recorder/)
- [Text to speech](https://support.microsoft.com/en-us/clipchamp/how-to-use-the-text-to-speech-feature)
- [Autocaptions and SRT](https://support.microsoft.com/en-us/clipchamp/how-to-use-autocaptions-in-clipchamp)
- [Media storage and processing](https://support.microsoft.com/en-us/clipchamp/how-clipchamp-stores-and-processes-media-files-in-editing-projects)

### DaVinci Resolve and other editors

- [DaVinci Resolve / Studio comparison](https://www.blackmagicdesign.com/products/davinciresolve/studio)
- [DaVinci Resolve editing page](https://www.blackmagicdesign.com/products/davinciresolve/edit)
- [Blackmagic release notes identifying Neural Engine subtitle feature](https://www.blackmagicdesign.com/media/partial/release/20230416-03)
- [Apple iMovie](https://www.apple.com/imovie/index.html)
- [CapCut export and paid-feature notes](https://www.capcut.com/resource/export-without-a-watermark-free-editors-vs-paid-triggers)
- [Canva pricing](https://www.canva.com/pricing/) — not verified during this research.

## Stedra production constraints

- [Production readiness](../videos/production-readiness.md): screen visibility is still a capture prerequisite; no audio/video has been created.
- [Promo script](../videos/promo/script.md) and [storyboard](../videos/promo/storyboard.md).
- [Series map](../videos/series/README.md) and episode scripts in `marketing/videos/series/`.
