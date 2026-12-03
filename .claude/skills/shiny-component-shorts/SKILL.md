---
name: shiny-component-shorts
description: Create Shiny Python/R, shinywidgets, shinychat, and shinyreact demos and narrated videos from widgets, components, apps, PRs, commits, changelogs, or blogs. Use for recordings, app-led widget showcases, detailed feature video series, and release reels.
---

# Shiny Component Shorts (Claude Code)

Create focused Shiny component demos and editorial videos that explain releases and blog posts through real software, source excerpts, figures, and verified results.

## Automatic production setup

Before planning a new video, create its production directory and run `scripts/bootstrap_skill.py --project-dir /absolute/path/to/production` with the selected Python interpreter. Do this yourself; do not ask the user to download, update, or copy the skill. For a series, bootstrap its parent directory before creating the feature directories.

Read the returned `.video-skill/SKILL.md`, then use that snapshot's references, assets, scripts, and requirements for the entire production. The bootstrap verifies the latest stable release's checksum and files, saves `skill-lock.json`, and reuses that version for every rerender and child segment. It never pulls into or overwrites the installed skill. The recording, batch, shot-preparation, and reel commands also enforce the pin automatically.

Existing productions with audio/video under `artifacts/` keep a snapshot of their current tools. Do not delete their lock or update them midway. If a download fails, retry once and report the concrete failure if it persists; never silently fall back to older tools. Use `--local` only for explicitly requested local-development or offline work. See [version management](references/version-management.md) for recovery and provenance. Idea-only requests and skill maintenance do not need a production snapshot.

## Vertical social shorts

Every vertical video for social media gets burned-in captions from measured word timing (`scripts/burn_captions.py`, see [social captions](references/social-captions.md)). Use `--style series` for showcase episodes. Set the whole phrase in steady white type on one translucent charcoal panel, including when it wraps to two lines. Vary the opening order and code-card theme across the series. Do not add an install walkthrough unless the user asks for one: open on the code or the app and show the integration directly, naming the package and shinywidgets in the first sentence.

Open every vertical short on an integration poster, before any footage (a [gallery integration episode](references/widget-integration-episodes.md) opens on its hook footage instead and keeps the cover as the thumbnail): the title is the integration's name from its page under `website/widgets/` plus "in Shiny", with a clean app frame as evidence and the poster cued to the first narration sentence (see [social captions](references/social-captions.md#open-on-an-integration-poster)).

## Core contract

**Release, changelog, and blog requests default to one detailed editorial video per distinct feature or idea.**
Start with [the reproducible editorial production workflow](references/editorial-production.md) and the bundled `assets/editorial-starter/`. Use the shared shot builder and validator instead of writing per-video image/padding/validation scripts.
Write `style: editorial` in every new `reel.yaml`, render with `--separate`, and follow
[references/changelog-reel.md](references/changelog-reel.md). Use real app
footage, source excerpts, figures, and measured results. Show a useful visual
immediately; keep titles small, use hard cuts, and let reading pauses breathe. Editorial videos include a context poster and a three-second opening title by default. For widget showcases, `context.layout: showcase` keeps the cover separate and opens on full-frame app footage. Author its label, specific title, and short outcome sentence in `context` in `source-shots.yaml` (or hand-authored `editorial.yaml`). The shared scripts use real opening evidence, preserve playback timing, and export the posters as thumbnails; see [context posters](references/editorial-production.md#context-posters-and-opening-titles).
Prefer genuine recorded app interactions and changing states when they illustrate the narration; use stills for code, figures, and evidence that need reading time. Build a concrete problem-to-result story; compare real runs, connect the relevant code to the app, and use evidence-based timelines for otherwise invisible behavior when helpful. Minimize added non-code text: omit production-status labels such as “runnable example” and “verified app captures” from all visible headers, footers, and graphics; keep provenance in the production index. Include only concise qualifications that viewers need to interpret the evidence, such as “Simulated query.” Optional narration captions should not obscure evidence. No decorative objects, animated backgrounds, typewriter effects, or feature-card interstitials. Preserve captured UI and source text.

For skill-created demos and graphics, do not put explanatory, simulation, timing, or production notes in a footer, including in the app UI itself. Explain simulated work in narration; if viewers need an on-screen qualification, show a brief, non-footer label near the evidence once when it matters. Review every captured app state and final shot in both orientations. An unwanted footer in an app, image, graphic, or overlay blocks delivery: fix the authored source and re-record or rebuild the affected shots, then review the new exports. Do not hide errors, required attribution, or essential limitations. Preserve user-provided apps and third-party captures; if their unwanted footer cannot be removed without altering them, report it rather than silently editing or obscuring it.

Make editorial videos feel like a developer walking a colleague through one real task: follow the same app state through the problem, action, result, relevant code, and return to the result. Show the actual app result before replacing it with an editorial summary. Include natural cursor travel, click, and response when useful, without invented interactions or motion for its own sake. Vary holds by meaning and reading difficulty. Write narration around the observed actions and consequences; see [editorial production](references/editorial-production.md#follow-one-observable-story).

Use the release name requested by the user consistently in video titles, on-screen labels, and narration (for example, “Shiny 1.9”); do not append “preview” unless they request it. Record the exact tested build and release status in the production provenance. Do not claim a version has shipped unless verified. For release videos, identify the release by its version alone, such as “Shiny 1.9,” across on-screen text, narration, and captions. Do not refer to a “blog,” “post,” or “release post” in the video. Keep source links and full attribution in the production index. When describing a published benchmark, say it was reported for the specified workload; preserve its conditions and distinguish it from a measurement made for the video. Do not imply that a cited result was measured locally.

Present explanatory results as concise, readable editorial summaries with prose typography and selective emphasis, not line-numbered code. Keep exact values, units, conditions, ordering, and source evidence. When a claim depends on seeing literal console output, a log, or source code, show the faithful original instead; do not disguise a rewritten summary as captured output. See [editorial production](references/editorial-production.md#format-explanatory-results).

In explanatory text, render API names, identifiers, arguments, commands, and code values as actual inline code: use a readable monospace face and subtle contrast while keeping surrounding prose proportional. Preserve exact spelling and make long identifiers readable in both orientations. Do not display raw Markdown backticks or rely on plain-text panels to interpret them. Verify the final frames; see [inline code in explanations](references/editorial-production.md#inline-code-in-explanations).

The three-action quota, middle-60% composition, mandatory code action, and
fixed activity cadence below apply to **standalone component recordings**.
Editorial segments instead use narration-cued shots, about 5% margins, and
independent portrait/landscape framing. Validate their media and cues with the
reel renderer; keep the source capture's error checks. Existing reels without
`style` retain their original behavior.

- Give each video one clear subject. For a changelog or blog, create one independently understandable video per selected point. Combine points into one reel only when the user explicitly asks for an overview or compilation.
- Prove the trick on screen through either a direct comparison or two-way proof.
- Use at least three meaningful actions and three visible state changes for recordings.
- Prefer Python Shiny Express unless the user requests R or R is materially clearer.
- Support Shiny for Python, R Shiny, shinychat, and posit-dev/shinyreact (React UI with a Python or R server) as demo targets; a chat demo follows every rule below and must never call a real LLM.
- Default to a true 9:16 vertical composition (1440×2560). Use landscape as the primary only on explicit request.
- Every recorded video ships as a pair: the primary orientation plus a companion in the other one (2560×1440 or 1440×2560), recorded from the same app, `actions.yaml`, and narration with `scripts/companion.py`. Cues anchor every reaction to the same words, so the narration stays in sync in both. Build the app to fill the middle band in a 720×1280 and a 1280×720 viewport (centered, fluid widths, no fixed heights), and preflight both. Skip the companion only when the user asks for one orientation.
- Keep the app small, realistic, and understandable without narration.
- Reserve the top 20% and bottom 20% of every frame for branding; make the app fill the available horizontal space in the middle 60% height band.
- Do not add a Shiny wordmark or other logo over the app or evidence by default; branding can be added during later editing. Only add one when the user explicitly requests it. The closing end card is the exception. By default, a narrated video ends on a silent end card with one next step: the Shiny wordmark, a short title such as “Try Shiny 1.9 today”, the install command, and “Learn more at shiny.posit.co”. Editorial videos get it automatically from `outro` in `reel.yaml`. Standalone component videos get it when `actions.yaml` has a top-level `outro`, so add `outro: true` or a mapping to every new standalone narrated short. Name a version on the card only for a release you verified has shipped. The card is the only call to action in the video; the narration ends on a conclusion and does not read the card aloud. For every py-shinywidgets video, set `outro.widget` to the featured package's display name. The end card reads “Use the <package> integration in Shiny apps using” and finishes the sentence with the bundled shinywidgets wordmark. The card links to `shinywidgets.org`. See [end card](references/editorial-production.md#end-card).
- Use only the Shiny preset palette, led by `#007BC2`, with `#1D1F21` text on light surfaces and `#FFFFFF` text on dark surfaces.
- Follow [visual style](references/visual-style.md) for bslib Shiny colors and fonts. Always use GitHub-style syntax highlighting for displayed code, in both orientations. Preserve captured app/document styling; apply this style to added labels and code excerpts.
- Use official Shiny, shinychat, and shinyreact documentation as the source of truth, and the source at the requested ref when the request starts from a changeset. Run the bundled shared scripts; never generate a demo-specific recorder or validator.
- Preserve natural speech and pauses. Fit the recording to the narration; never accelerate the voice or trim pauses to hit the target duration. If the local voice runs fast, add pause tags or split long sentences so the engine pauses more, then shorten the script if it runs long, and regenerate before recording; never accept a rushed take. Keep `speaking_rate` at 1.0 for Qwen, the default engine: its speed control time-stretches the finished audio, and the batch rejects any other value.
- R Shiny recordings can use `capture: paparazzi` in `actions.yaml`; the recording contract explains optional R dependencies, the exported-video clock bridge, and the shared narration checks.
- Time narrated videos from measured word timing, not by ear: anchor each reaction and the code card to its phrase with a `cue` action, and read the transcript check instead of guessing from silence gaps. Listening is extra verification when available; never claim it when it was not.
- Never ship or record an app while a **Shiny Client Errors** panel is visible. Give every input a stable ID and use unique output IDs; any detected client-error panel is a blocking failure.
- Treat runnable demo projects and their media as disposable outputs. Unless the user provides another destination, create them under `generated/demo-name/`, which is gitignored; never add generated demo directories or example-specific artifact tests to repository source.

Read [references/creative-playbook.md](references/creative-playbook.md) before choosing the feature or writing the app. For recordings or editing, also read [references/short-form-pacing.md](references/short-form-pacing.md) and [references/recording-contract.md](references/recording-contract.md). For narration audio or cost reporting, read [references/tts-and-costs.md](references/tts-and-costs.md). For a pull request, commit, SHA, or any shinychat demo, read [references/changeset-sourcing.md](references/changeset-sourcing.md). For a changelog reel, read [references/changelog-reel.md](references/changelog-reel.md).

For any shinyreact request, also read [references/shinyreact.md](references/shinyreact.md) for package setup, frontend files, and code-card source selection.

For component recordings, follow [component production](references/component-production.md): preview every state in both orientations before audio, extract real source ranges, resolve code holds from measured narration, and wait for explicit completion when possible.

## Session and context budget
Every turn re-reads the whole session, so a long one keeps paying for its own history. None of the rules below change what ships; they change what it costs to ship.

- Use an isolated production directory and review loop for each video. When a release/blog series is requested, coordinate and finish every selected point; do not stop after the first video. Create separate chats only when the user requests them.
- Before writing `actions.yaml` (and before dispatching a subagent, on a runtime that has one), verify every selector the storyboard needs yourself with a throwaway script against the running app — go past "is it attached": confirm the interaction semantics the storyboard depends on (hover vs. click vs. both to open a control, whether a popover dismisses on the next action) and disambiguate any selector matching more than one element (e.g. `:nth-match()` when several targets share a class). A miss discovered live inside the record loop costs a full record → encode → validate cycle, not a page load.
- Run `record_demo.py --dry-run --preview-states` yourself once the app and a first-draft `actions.yaml` exist, before handing the recording work off (to a subagent, if the runtime has one, or before your own recording pass otherwise). Start from a clean preflight and a verified selector list, not selector discovery.
- Run each video's audio → timing → record → validate → merge → review loop in a subagent when the runtime supports subagents, even for a single video. Hand it the video directory, the recorder and validator commands, the acceptance checks, and the selectors and interaction facts already verified above; take back the verdict and the fixes it applied, not its transcript. Re-run `--dry-run` after any further change to the app or `actions.yaml`.
- Inspect every code excerpt and important state through the phone-size sheets from `review_frames.py` and state preflight, never through four full-resolution PNGs.
- Read a file once. When you need it again, re-read the range you need instead of the whole script.

## Choose the workflow
Create only what the user requested. For `shinywidgets`, `py-shinywidgets`, or supported Jupyter widget showcases, read [references/widget-showcases.md](references/widget-showcases.md) and use the [widget starter](assets/widget-starter/). Default to one app-led video per widget and one hidden behavior. Open on the visible consequence, keep the app moving, keep setup brief, and return from one short source excerpt to the live result. Write narration like a developer explaining a task to a coworker, not a package tour. Reuse editorial framing and tools instead of the 45-second component quotas. For an app from the shinywidgets gallery, a widget integration video, or the "You Can Build This with Shiny" series, read [references/widget-integration-episodes.md](references/widget-integration-episodes.md) first. Take the episode from the catalog in the [integration episode starter](assets/integration-episode-starter/) and confirm it against the gallery `app.py`. Each episode runs 45–55 seconds in four beats: the interaction and its result in the first three seconds, the working app, the libraries and what shinywidgets connects, then one highlighted accessor line and the name of the gallery example. Name no package before the third beat. The last sentence is the catalog's closing line, spoken over the end card. Apply the episode's planned `look` with the starter's `look.py`; never choose the caption style, code theme, or beat order yourself. `look.py apply` sets `outro.widget` from the first integration in the catalog.

### Idea only
Return:

1. Component and language
2. Best video angle
3. Problem-led hook
4. Mini-app concept
5. Three to five variations
6. A 45-second storyboard
7. An exact action → visible reaction plan with at least three planning beats

Do not create files, recording automation, audio, or cost reports.

### Multi-video series
For release/changelog/blog series, use the dedicated workflow below; its points are not subject to the component-variation cap or backdrop rotation. Use this workflow when the user asks for multiple videos about one component. Create no more than five videos for that component, even if the user requests more.

1. Research the component once, then identify up to five genuinely distinct visual behaviors.
2. Score every behavior with the creative playbook's feature questions. Omit weak ideas rather than padding the series to the requested count.
3. Give each video its own complete idea-only deliverables: angle, problem-led hook, mini-app concept, variations, 45-second storyboard, and action → visible reaction plan.
4. Keep one video focused on one hidden behavior. Changes to labels, data, colors, narration, or setting alone do not make a distinct video.
5. Make the videos independently producible and order them strongest first.
6. Before implementation, assign each video a one-line visual direction covering backdrop mode, palette, typography, composition, and setting. For series of three or more, include both light and dark or color-led treatments, and do not let one backdrop treatment dominate more than about half the series unless the user requests a fixed brand system or the component behavior requires it.
7. When audio is requested, assign each video a one-line performance direction covering persona, emotional arc, pace, and one or two purposeful inline cues. Vary the delivery across the series without turning every short into a character voice.

For implementation, use hybrid orchestration when the runtime supports subagents: the lead agent owns shared research, scoring, ordering, visual and performance directions, and final acceptance. Dispatch up to three subagents at once, give each one an isolated video directory, and handle any remaining videos in a second wave. Subagents implement and verify only their assigned video; deterministic TTS, Playwright, FFmpeg, and validation work uses the batch processor rather than subagents.

If the user requests runnable apps, recordings, or finished videos, apply the corresponding workflow separately to each selected idea. Use one directory per video and verify every requested output independently.

### Runnable app

Create the idea deliverables plus a minimal `app.py` or `app.R` (and the frontend files for shinyreact). Run the app and verify the chosen behavior. Do not create recording or narration files unless requested.

### Existing app

Use this workflow when the user provides a local path to an existing R Shiny or Shiny for Python app, including a shinyreact frontend, and wants one fascinating behavior other developers should know about.

1. Resolve the path. If it points to `app.R` or `app.py`, use its parent as the app directory. Inspect the entry point, modules, dependency manifests, and local run instructions before starting the app. Detect the language from the source; ask only when both runtimes are plausible.
2. Do not modify, copy, or restyle the existing app unless the user explicitly asks for source changes. Preserve its typography, palette, layout, data, and behavior.
3. Run the app locally in its declared environment and inspect the rendered UI. Do not expose secrets or trigger external writes, messages, purchases, destructive operations, or production-data mutations while exploring or recording.
4. Inventory surprising reactive behavior, server-driven updates, validation, layout changes, accessibility, or state synchronization already present in the app. Choose one behavior that passes the creative playbook's proof rule, has a concise existing source line, and supports three meaningful action → reaction beats.
5. Keep the original app as the recording subject. Put `actions.yaml`, narration, and `artifacts/` in a sidecar such as `generated/demo-name/`. Run the recorder with that directory as `--project-dir`, the existing source directory as `--app-dir`, and the detected `--app-type r|python`; pass the same two directories to the validator.
6. If no behavior passes the proof rule, report the strongest near-misses and why they are not visually provable; do not manufacture interactions or quietly rewrite the app.

### Changeset: pull request, commit, or SHA

Use this workflow when the user supplies a pull request, a commit URL, a bare SHA, or a release tag from `rstudio/shiny`, `posit-dev/py-shiny`, `posit-dev/shinychat`, or `posit-dev/shinyreact` and wants a video about what changed. Read [references/changeset-sourcing.md](references/changeset-sourcing.md) first.

1. Resolve the reference to a repo plus a PR number or SHA with `gh`, then read the changelog or `NEWS.md` entry in the diff before the code. Detect the language from the changed package: `pkg-py/` is Python, `pkg-r/` is R; shinyreact `pkg-js/` changes affect the shared client, so prefer Python unless the user requests R.
2. Find the one user-facing behavior in the diff. Public UI functions, server update functions, CSS, and bundled JS outrank docs, tests, typing, CI, and dependency bumps. One changeset is one video; list the other candidates instead of merging them.
3. If nothing in the changeset is visually provable, say so, name the strongest near-misses, and offer a released behavior in the same component instead. Never manufacture a demo for an internal change.
4. Install the changeset build into a throwaway environment for the demo: a venv for Python, run with that venv's interpreter because it also serves the app; a demo-local `R_LIBS_USER` library for R. Install language dependencies as they are needed, and never change the user's global R library without asking. Confirm the changed function, argument, and default in the installed build — not in the diff — before writing the app.
5. Record the resolved repo, SHA, PR URL, and installed version in `changeset.md` beside the app. Do not name a release number in narration unless the release notes confirm the behavior shipped in it.
6. Then continue with the requested deliverable: idea only, runnable app, silent recording, or narrated video.

### Changelog or blog video series

Use this workflow when the user links a Shiny changelog (`CHANGELOG.md` or `NEWS.md`) or asks for a video of the new features in the unreleased version or a named release. Read [references/changelog-reel.md](references/changelog-reel.md) first.

1. Read the release or whole blog post and its linked sources. Inventory distinct user-facing features or ideas. For a release, use `scripts/changelog_features.py` and read the linked pull requests. Cover each selected point in its own video; closely related API bullets can share a video when they explain the same workflow. The six-feature limit belongs to a combined reel, not a series.
2. Plan a complete explanation for each point: the situation, what changes, a working example, the decisive implementation detail, an actual result, and a useful limitation or edge case when relevant. Start around 60–120 seconds per point and let the explanation set the length. Do not enforce 15–25-second segments, a 45-second ceiling, or a fixed spoken-word quota. Leave room to read code and understand the result.
3. Give every point its own source/narration directory with `editorial.yaml`. Keep the natural editorial style: real app footage, faithful source excerpts, source figures, actual test output, and restrained highlights. Each video must make sense without watching another part. Series numbering is optional metadata; it must not replace a meaningful title or opening context.
4. Write the scripts as one set: vary each video's opening and ending, keep a transition phrase to one script, speak actions in the first person, and run `scripts/check_narration_voice.py --series <series>` to catch shared phrasing (see [vary the series](references/changelog-reel.md#vary-the-series)). Then generate new narration for the expanded explanation using the saved local voice, or import user-supplied narration. Resolve shots against measured word timing. Do not stretch or pad a short overview voice track to manufacture detail. Run the batch narration phase for all points; editorial scripts automatically bypass component-short word/tag quotas and the 25-second reel warning.
5. Write one `style: editorial` `reel.yaml` listing the selected points and run `scripts/stitch_reel.py --reel-dir <series> --separate`. Each point gets its own portrait and landscape exports, title, thumbnail, timing report, and review sheets under `artifacts/series/`. `artifacts/series.json` indexes the outputs. Inspect and validate each delivered video independently.

For a blog, organize around its teachable ideas and examples rather than its headings. For an explicitly requested combined overview, omit `--separate` and use the shorter overview pacing in the reference; open the overview on the one idea behind the points and connect them, rather than reading one sentence per feature, and never title it by its length. Keep that optional compilation separate from the detailed series.

### Don't do this, do this instead

Use this workflow when contrasting a common Shiny anti-pattern or legacy workaround with modern, idiomatic Shiny components (e.g. standard buttons vs. async task buttons, manual JS/CSS vs. native layout parameters).

1. Frame the hook around a recognizable developer mistake or pain point (*"Stop writing boilerplate just to..."* or *"Don't do this in Shiny..."*).
2. Structure the app as either a dual-card comparison (Classic/Anti-pattern card vs. Modern/Idiomatic card) or a clean mode-switched state.
3. Follow the 3-beat interaction arc:
   - **Beat 1 (The Trap)**: Trigger the anti-pattern (e.g., rapid double-clicks causing duplicate submissions or clunky layout overflows).
   - **Beat 2 (The Fix)**: Interact with the modern Shiny component (e.g., automatic loading spinner and lock with `input_task_button`).
   - **Beat 3 (The Proof)**: Prove identical state resolution with zero boilerplate, followed by a code card comparing `before` (anti-pattern) to `text` (idiomatic Shiny).
4. Keep the visual styling strictly within the Shiny Bootstrap preset palette with light or dark mode and accessible contrast.

### Silent recording

Create this minimum structure:

```text
generated/demo-name/
├── app.py or app.R
├── actions.yaml
└── artifacts/
    ├── narration.txt
    ├── demo.webm
    ├── demo.mp4
    ├── recording.json
    └── final.png
```

Write the complete narration prompt envelope defined in the creative playbook even for a silent recording, so action timing has a concrete target. Do not write only the transcript, and do not call a paid TTS API unless audio is requested. When no audio was requested, do not check for, mention, or ask the user for `GEMINI_API_KEY` or `GOOGLE_API_KEY` — the narration envelope exists only as a timing target. Silent projects run `record_demo.py` and `validate_demo.py` directly (without `--require-audio`); do not route them through the batch finish phase, which requires narration audio.

Preflight first — it starts the app, resolves every selector, checks for a client-error panel, and writes `artifacts/preflight.png` plus a phone-size copy, without recording anything:

```bash
python .claude/skills/shiny-component-shorts/scripts/record_demo.py \
  --project-dir generated/demo-name \
  --app-type python \
  --actions actions.yaml \
  --dry-run
```

Fix every reported problem, then run the bundled shared recorder with the same arguments minus `--dry-run`:

```bash
python .claude/skills/shiny-component-shorts/scripts/record_demo.py \
  --project-dir generated/demo-name \
  --app-type python \
  --actions actions.yaml
```

Then validate it:

```bash
python .claude/skills/shiny-component-shorts/scripts/validate_demo.py \
  --project-dir generated/demo-name
```

The validator prints a summary and writes the full report to `artifacts/validation.json`; read that file only when the summary is not enough. Treat validator errors as blocking. Missing-overlay warnings are expected for clean recordings and do not need to be fixed.

Then record, validate, and review the companion orientation in one step:

```bash
python .claude/skills/shiny-component-shorts/scripts/companion.py \
  --project-dir generated/demo-name
```

Pass `--dry-run` first to preflight the companion layout, and `--app-dir` when the app lives outside the project directory. The companion lives in `artifacts/<orientation>/` and its finished video is copied to `artifacts/demo-<orientation>.mp4` (or `final_with_audio-<orientation>.mp4` when narrated). Never edit the companion's `actions.yaml`; it is regenerated from the primary one. `companion.py` also writes both cover images (`thumbnail.py`), using the `title:` in `actions.yaml` for the title plate.

Then build the review sheet and inspect that single image:

```bash
python .claude/skills/shiny-component-shorts/scripts/review_frames.py \
  --project-dir generated/demo-name
```

### Batch processing (parallel, cached, and timing-safe)

Generate and measure narration for every selected demo first:

```bash
python .claude/skills/shiny-component-shorts/scripts/batch_process.py \
  --phase narration \
  --dirs "generated/*-shorts" \
  --tts-concurrency 3
```

For each demo, the narration phase writes word timing and a transcript check to `artifacts/narration-timing.json` and fails a take that says something other than the transcript. It also runs `check_narration_voice.py` and reports stylistic warnings before synthesis; empty text and non-speech cues remain blocking errors. Read its differences, anchor `actions.yaml` with `cue` actions quoting the phrases that describe each reaction, and run the recorder's `--dry-run` to see every cue resolved to a video time. For new local narration, run `--phase takes` first to generate, loudness-match, rank, and pin a take (see the TTS reference). Then explicitly approve those exact inputs and finish the videos:

```bash
python .claude/skills/shiny-component-shorts/scripts/batch_process.py \
  --phase finish --approve-timing \
  --dirs "generated/*-shorts" \
  --record-concurrency 2 \
  --merge-concurrency 2 \
  --validate-concurrency 3
```

The timing approval is bound to hashes of the current WAV, timing report, and actions file; changing any of them requires another review and approval. Recording defaults to two concurrent browsers to avoid resource contention. Merging always calls `merge_audio.py`, and validation always reruns even for cached recordings. The finish phase records each video's companion orientation with `companion.py` at the same time as the primary, on its own port, within the same `--record-concurrency` budget (cached like the other steps), and reports it as `Companion=`. A failed companion fails the batch. After the primary validates, it writes cover images with `thumbnail.py`: `artifacts/thumbnail.jpg` and `artifacts/thumbnail-<orientation>.jpg`. Give `actions.yaml` a short top-level `title:` (4–8 words) for the thumbnail's title plate. Only legacy combined-reel segments receive the 25-second narration warning; detailed editorial videos have no short-segment limit. Use `--force` only to rebuild the selected phase. The old combined `--tts --merge` invocation is deprecated because it skips the timing-adjustment gate.

To lock a specific voice or model for one video, add an optional `tts-settings.json` beside its app containing `{"voice": "Kore", "model": "gemini-3.8-flash-tts"}`. The batch processor passes these settings to the TTS generator and includes the file in that video's narration cache key.

For new narrated videos in this workspace, default to local voice cloning with saved voice `karan` unless the user chooses another provider or supplies narration. Start or reuse the local REST service as described in the TTS reference and write explicit per-video settings. Users can select another saved voice or tweak engine, quality, language, and reference transcript. After every change, regenerate narration and retime the recording.

To clone narration locally, set `provider` to `local-voice-cloning` and optionally choose one voice source (omitting both defaults to `karan`). Use `{"provider": "local-voice-cloning", "saved_voice": "karan"}` for a WAV in the local engine's `voice_samples/` directory, or `{"provider": "local-voice-cloning", "reference_voice": "/path/to/sample.wav"}` for a supplied recording. Optional local settings are `reference_text`, `quality`, `language`, `engine_dir`, `api_url`, and `engine`; see the TTS reference for selection and pause handling. Narration can use `[pause 2s]` for an exact silence of that length (local voice only). The local path calls no paid API and is part of the same narration cache and timing-approval gate.

To reuse existing narration instead of generating TTS for one video, set `{"audio_source": "path/to/narrated.mp4"}` in that video's `tts-settings.json` (a WAV, MP3, or narrated video file; relative paths resolve against the video directory). The narration phase then extracts and measures that audio via `import_narration.py` with no Gemini call and no API key, and includes the source file in the cache key. `audio_source` cannot be combined with `voice` or `model`.

After the batch succeeds, each assigned agent must still inspect the first, reveal, every code block, and final frames at phone size — through that video's `review_frames.py` sheet — and listen to the final video. The lead agent accepts the series only after every subagent reports those checks and the lead confirms every requested output independently.

### Narrated or finished video

Generate the audio before recording so action timing follows the real narration instead of a word-count estimate:

1. Write a one-line performance direction — persona, emotional arc, pace, and one or two purposeful inline cues — for every narrated video. Write `artifacts/narration.txt` against it and generate `artifacts/narration.wav` (see [references/tts-and-costs.md](references/tts-and-costs.md)); for new local narration, generate three takes with `batch_process.py --phase takes` and pin the ranked choice. When the user supplies existing narration — a WAV or a previously narrated video — import it with `import_narration.py` instead of calling TTS; the transcript in `narration.txt` must match what that audio actually says, so write it to match the recording and never rewrite it for style.
2. Measure the audio with `align_narration.py --project-dir generated/demo-name` (the batch narration phase runs it for you). It writes each word's spoken time and a transcript check to `artifacts/narration-timing.json` and fails when the audio differs from the transcript or contains a vocalization; regenerate rather than record over a failing take.
3. Author `actions.yaml` with a `cue` before each reaction and before the code card, quoting the transcript phrase that describes it. The recorder then lands each reaction on its phrase at any machine speed. Cue the first action to a word about 1.5–3 s in so it is visible during the hook, and let the video run one to three seconds past the narration.
4. Preflight with `record_demo.py --dry-run`, then record and validate with `--require-audio`, then merge with the bundled script:

```bash
python .claude/skills/shiny-component-shorts/scripts/merge_audio.py \
  --project-dir generated/demo-name
```

It measures loudness and uses constant gain toward -14 LUFS within -1.5 dBTP headroom, accepting a quieter result to preserve dynamics. For an approved take, use `--preserve-audio` or batch `"audio_processing": "preserve"` to bypass gain and filtering. In both modes it starts the narration 0.15 s into the video (the offset every cue is timed to), fades only the silent tail after the last word, encodes 48 kHz 192 kbps AAC, copies video, and pads the final hold. An optional faint instrumental music bed (`--bed`, or `bed:` + `bed_lufs:` in `reel.yaml`, or `"music_bed"` in `tts-settings.json`) sits 20–24 LU under the voice (`-38` to `-34` LUFS) so it never fights the voiceover; generate one with `scripts/generate_music_bed.py --output <bed.wav>` (Gemini Lyria) when requested, and disclose it when used. Use the shared helper so merge behavior stays consistent.

If edited overlays are requested, preserve `artifacts/demo.mp4` as the clean browser recording and write edited outputs separately. Do not overwrite the clean recording.

## Planning beats and clean recordings

`Reveal`, `Proof`, `Code`, and `Payoff` are internal storyboard labels, never on-screen text. Do not add `beat`, `label`, or `caption` actions to `actions.yaml`, and omit the top-level `overlays` block — the browser deliverable is a clean recording of the app. See [references/recording-contract.md](references/recording-contract.md).

## Research and concept selection
1. Inspect the official docs for the named component.
2. List the genuinely visual behaviors: updates, reactive values, layout effects, validation, accessibility, or state changes.
3. Reject behaviors that need explanation before they become visible.
4. Choose the strongest behavior that supports a direct comparison or two-way proof without unrelated controls.
5. Confirm the exact API names and selectors before writing the app.

If the proposed action plan cannot produce three meaningful reactions from the same trick, choose a stronger angle.

## App rules
- Prefer one primary card or panel sized for a vertical frame.
- The font rule works in both languages: use `tags$head(tags$link(...), tags$style(...))` in R Shiny and `ui.tags.head(ui.tags.link(...), ui.tags.style(...))` in Shiny for Python.
- Do not render a visible app title, page title, eyebrow, kicker, series label, or oversized marketing headline. Keep the problem-led hook in the storyboard, narration, or later edit; start the app UI directly with the component or its realistic field/task label.
- Keep the top 20% and bottom 20% visually empty; leave it clear for later editing. In the middle band, use 3–5% side gutters, remove narrow desktop `max-width` constraints, and stretch the primary panel across the available horizontal space.
- Use the Shiny preset palette consistently: primary `#007BC2`; light surfaces `#FFFFFF`/`#F8F8F8` with `#1D1F21` primary text and `#48505F` secondary text; dark surfaces `#1D1F21`/`#202020` with `#FFFFFF` primary text and `#CDD4DA` secondary text. Use other Shiny semantic colors only when they convey state.
- Use tiny inline data or built-in data.
- Use Font Awesome icons where a small inline icon makes a label, button, or state readout easier to scan: `from faicons import icon_svg` in Shiny for Python, `fontawesome::fa()` or `shiny::icon()` in R. Match the icon to the adjacent text color and size, and skip icons that would be pure decoration or one per element by rote.
- Use realistic labels and uneven values; avoid lorem ipsum, `Item 1`, `foo`, or synthetic filler.
- Give every control visible breathing room: nothing inside a control may touch its border. When restyling radios or checkboxes into segmented buttons or chips, hide the native input (stretch it invisibly across the whole hit area) instead of leaving the widget dot pressed against an edge, keep the label centered, and keep at least 10 px of padding on every side. Inspect a rendered screenshot of every custom-styled control before recording.
- Add stable input IDs and selectors for every recorded target; no random Bootstrap-generated IDs.
- Give every Shiny output a unique output ID across the complete rendered page, including conditional UI and repeated components.
- Keep the code card verbatim from the app: every `before`, `text`, and `after` line must exist in the app source with its original relative indentation (the validator allows only one uniform dedent across the whole card). Copy lines exactly; never condense, reorder, or re-wrap them.
- Do not add decorative controls just to create motion.
- Make comparison states visible in the same composition when practical.

## Story and narration rules

Use this sequence:

| Time | Beat | Required behavior |
| ---: | --- | --- |
| 0–4 s | Problem | Begin the first meaningful action by second 2 |
| 4–12 s | Reveal | Show the hidden behavior clearly |
| 12–27 s | Proof | Repeat, reverse, or contrast it |
| 27–40 s | Code | Show a complete source excerpt, explain its highlighted line, then leave a reading pause |
| 40–45 s | Payoff | End on the strongest result while the narration concludes |

For a standalone 45-second component short, keep narration around 95–130 spoken words. Detailed editorial series use the length their explanation needs. Make every sentence describe something literally visible. Rewrite every transcript you write with the `simple-english` skill in pragmatic mode before you save `narration.txt` or generate audio; this is required for every script you write, including silent timing envelopes, and never for a transcript of user-supplied audio. Take from it only the meaning rules: one thought per sentence, active voice, simple tenses, one name per thing, and no hedges or filler. Keep contractions (spoken English uses them, so they override rule 4.2), address the viewer as "you", and never rewrite code names, labels, or values. Its short-sentence rhythm does not apply: sentence length, fragments, openers, and cadence belong to the speech-texture pass in [references/creative-playbook.md](references/creative-playbook.md) — put back fragments and one or two discourse openers, vary sentence lengths and openers, and keep parallel cadences and tidy lists out; `scripts/check_narration_voice.py` reports stylistic advice before audio is generated; do not add filler to satisfy its rhythm heuristics. Talk like a developer showing a coworker something at their desk, never like an ad: no hype words, no pitch questions about the viewer's pain, no exclamation marks, and no spoken call to action (see "Talk, don't pitch" in the creative playbook). End every script on a conclusion: one or two plain sentences on what the viewer now knows and when it matters to them, built only from what was on screen (see "End on a conclusion" in the creative playbook). The end card carries the call to action, so the narrator never says it. Avoid stock AI phrasing, parameter tours, and forced punchlines. Never use laughter, giggling, chuckling, or other non-speech vocalizations. For audio, use the prompt-and-tag hierarchy and verification rules in [references/tts-and-costs.md](references/tts-and-costs.md); tags must support the visible moment rather than decorate every sentence.

## Recording rules

- Author `actions.yaml` from the storyboard, not after recording.
- The recorder pre-validates every selector on the loaded page and fails fast listing any that are missing; fix the app or the selector, never loosen a selector to something unstable. Run `--dry-run` first so that check happens before a full take, not during one.
- Use `type` for text visibly entered by a person and `fill` only for clearing or paste-like actions.
- Keep ordinary waits between 500 and 3000 ms; vary them and let the biggest reveal breathe.
- Keep the total wait before the first meaningful action at or under 1500 ms; the first action must be underway while the narration's opening words are spoken. The validator rejects opening waits over 2000 ms.
- In narrated videos, put a `cue` directly before at least three meaningful actions and before the `code` action; the validator rejects a cued reaction more than 1.0 s early or 0.5 s late for its phrase.
- Use static `code` excerpts timed to their explanations. Show complete code immediately, with a real filename, line numbers, GitHub highlighting, and no simulated editor chrome or typing. Prefer 4–7 relevant source lines and one highlighted detail. Portrait code occupies the full frame; landscape places it beside the app. Explain one block, leave a reading pause, then demonstrate its result. Use a second excerpt when the explanation needs another function; let the video grow beyond 45 seconds instead of squeezing it in.
- Use the recorder’s macOS-style pointer: a black arrow with a white outline and subtle shadow. Keep clicks restrained and hide the pointer during source-code shots.
- Do not use `zoom` or any camera punch-in; the recorder rejects it. Make readouts phone-legible through the app's own type sizes instead.
- In horizontal mode, the `code` action must use the recorder's side-by-side layout so the app remains visible beside the code; do not cover the app with the code panel.
- Keep the action sequence at least as long as the estimated narration. When it comes up short, lengthen the holds after reveals or add another proof beat; never pad the opening wait — that delays the first action past the narration's hook.
- End with `screenshot: {path: "artifacts/final.png"}`.
- Treat any **Shiny Client Errors** panel, including a duplicate-output-ID warning, as a blocking failure. Fix the app and restart the full recording; never dismiss or crop out the panel.
- Let selector, server, browser, FFmpeg, and validation failures stop the workflow.
- Never kill an unknown process to reclaim a port; the recorder refuses occupied ports and retries flaky app startups on its own.

## Verification gate

Do not report completion until all requested outputs exist and are non-empty.

For an app:

- Start it and exercise the chosen behavior.
- Confirm reactive output and stable selectors.

For a recording:

- Run `validate_demo.py` successfully; missing-overlay warnings are expected for clean recordings.
- Confirm `artifacts/demo.mp4` is 1440×2560 unless landscape was explicitly requested.
- Build `artifacts/review.png` with `review_frames.py` and inspect that one sheet: it holds the first, reveal, every code block, and final frames at phone size. Confirm no planning beat names or progress rail appear over the app.
- Confirm no **Shiny Client Errors** panel appears in any tile; the shared recorder also fails when it detects one.
- Confirm the visible cursor reaches each interactive target.
- Confirm the narration would finish before the video ends.
- For narrated videos, read the validator's `timing (visible action → narration sentence)` lines; each cued reaction shows its offset from its phrase and must sit within −1.0 to +0.5 s. A `no sentence` landing means that action drifted outside the spoken track.

For audio:

- For new local narration, use conversational transcript wording and choose between three fresh takes with `--phase takes`: it matches their loudness and ranks them by transcript accuracy, pace, pauses, and clipping. Audition the top takes when listening is available; follow [references/tts-and-costs.md](references/tts-and-costs.md#choose-a-natural-local-take).
- Confirm `transcript_check` in `artifacts/narration-timing.json` passes, and read its differences for mispronounced code names.
- Confirm `artifacts/narration.wav` and `artifacts/final_with_audio.mp4` are non-empty. In both orientations, confirm that the end card appears after the last spoken word, or on the first word of the closing line for a gallery episode. Check the title, wordmark, command, and link against the featured package and verified release status.
- When listening is available, watch the final video with sound at normal playback speed and confirm each reaction and code reveal against its spoken phrase. When it is not, rely on the transcript check and the cue offsets, and say that the result was not auditioned.
- Listen for truncation, incorrect code pronunciation, mismatched timing, laughing, giggling, chuckling, or any other unintended vocal sound.
- Check background continuity around words and sentence gaps in both the WAV and merged video. Hiss switching into silence needs the noise-floor workflow in [references/tts-and-costs.md](references/tts-and-costs.md#continuous-background-and-speech-transitions), not simply shorter pauses. Disclose when listening was unavailable; technical checks alone do not establish audible quality.

Do not claim an artifact was generated if its file does not exist.

## Cost reporting (Claude Code)

End every artifact-generating workflow with a `Cost report` section; when writing a demo directory, also write it to `artifacts/cost-report.md`.

| Service | Usage | Cost | Status |
| --- | ---: | ---: | --- |
| Gemini 3.1 Flash TTS | tokens + audio duration | $ estimate | Paid-tier list-price estimate |
| Claude Code | session tokens | $ estimate | List-price estimate from session transcript |
| Local tools | FFmpeg, Playwright, Shiny | $0 API cost | Local compute not priced |

Rules:

1. Read Gemini usage from `artifacts/narration.usage.json`; report exact tokens, label dollars as a paid-tier list-price estimate.
2. Estimate the interactive session cost with the bundled `scripts/claude_session_cost.py`:

   ```bash
   python3 .claude/skills/shiny-component-shorts/scripts/claude_session_cost.py \
     --project-dir ~/.claude/projects/<project-slug> \
     --session <session-uuid>   # omit to use the most recent transcript
   ```

   It measures the whole session so far; for a per-video figure run it before and after and report the delta. Point the user at `/cost` for the harness-reported value.
3. Match the label to the billing model: usage-billed accounts — the estimate approximates the actual charge; subscription accounts — report it as list-price equivalent, never as the invoice amount.
4. State the pricing date and currency. Never invent unavailable usage numbers.

## Final response

Lead with what was created and verified. Link to the app and the final requested media. Mention any intentionally omitted optional outputs, then the cost report when applicable.
