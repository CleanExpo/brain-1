---
type: creator-intel
handle: BenAI92
name: Ben AI
channel_id: UC3KK7ENB_ierAXvrxVNnbZQ
youtube: https://www.youtube.com/@BenAI92
x: "not found on channel page"
read: 2026-12-15
videos_read: 5
---

# Ben AI (@BenAI92)

**Who:** Says he is a three-time founder running an AI agency and an AI community (his own words); rest UNVERIFIED.
**Focus:** Claude-based video editing, design systems, token budgeting.
**Useful for Synthex:** High. Storyboard-first video pipeline, design-system-first output and per-task cost tracking.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11 (exact date not in extract) | I Fully Automated My Video Editing With Claude | https://www.youtube.com/watch?v=tHhlKXpJEHE | Exa crawl at 60000-char limit, full transcript (about 20k chars) read |
| 2026-11 (exact date not in extract) | Claude Design 2.0 (Master it in 17 min) | https://www.youtube.com/watch?v=6JkQlMufzGE | Exa crawl at 60000-char limit, full transcript (about 23k chars) read |
| 2026-11 (exact date not in extract) | How to Instantly Optimize Your Claude Budget with ONE Skill | https://www.youtube.com/watch?v=pULHlDNvmd4 | Exa crawl at 60000-char limit, full transcript (about 20k chars) read |
| 2026-12-09 | Anthropic Just Dropped 6 MASSIVE Features (Master them in 20 minutes) | https://www.youtube.com/watch?v=s5QNBNHzFEw | Exa crawl at 60000-char limit, full transcript (about 25k chars) |
| 2026-12-11 | Claude's New Projects Will Truly Change How You Work | https://www.youtube.com/watch?v=7xobCdCPdlU | Exa crawl 2026-12-15, full transcript (about 23k chars, 16:46; own-product pitch mid-video) |

## Practices worth copying
| # | Practice | Video (URL + rough section) | Fits |
|---|---|---|---|
| 1 | Cut video from the audio: transcribe with Whisper locally (word timestamps), give the agent the original script, rule "always keep the last take" | tHhlKXpJEHE, step 1 (opening minutes) | Synthex, business-card films |
| 2 | Preview cuts in HyperFrames or Remotion before rendering, so a bad cut is caught without an hour-long render | tHhlKXpJEHE, step 1 | Synthex |
| 3 | Build a separate video design system first (fonts, colours, component list, motion speed, min text size for phones, camera position) from references; save a local copy for the editing skill | tHhlKXpJEHE, step 2 | Synthex |
| 4 | Storyboard as a live artifact, human approves before any animation is built (avoids full rebuilds per change) | tHhlKXpJEHE, step 3 | Synthex |
| 5 | Use the expensive model once to get one good run, turn it into a skill, then run the skill on a cheaper model | 6JkQlMufzGE, Fable cost section | Synthex |
| 6 | Landing pages: design system + reference pages + goal/CTA/audience + copy modelled on top-5 niche competitors; request 2-3 variations on a canvas; audit result with Impeccable | 6JkQlMufzGE, landing page section | Synthex |
| 7 | Per-task cost tracking: dollar cost per task and per step, estimate before run, budget cap that stops the run, weekly spend-review skill | pULHlDNvmd4, whole video | Synthex, Unite-Group |
| 8 | Save repeat-run intermediate lists to a folder so expensive connector steps are skipped next time (his example: connector lookup was about 6 of 13 dollars) | pULHlDNvmd4, feature 1 | Synthex |
| 9 | Build motion graphics as HTML, render with HyperFrames; captions placed from the word-level timestamps so each graphic and caption word lands on time; leave the camera area clear in every frame | tHhlKXpJEHE, step 4 (build/render) | Synthex |
| 10 | Generate many variants cheaply (he makes about 50 thumbnail variants) because a larger pool raises the chance one is good; Claude designs in code, so photoreal people/products need an image model | 6JkQlMufzGE, thumbnails/images section | Synthex (photoreal part conflicts with real-images-only: use owned photos) |
| 11 | Model and effort rules: Haiku for easy-to-check jobs, Sonnet when the task fits one sentence, Fable for open-ended accuracy-critical work, Opus for most else; low effort for simple or back-and-forth, high when a mistake costs money/client/decision, max for walk-away critical jobs | pULHlDNvmd4, model/effort section (second half) | Synthex |
| 12 | Weekly scheduled spend-review report (his team: over $2,000 across 250 tasks in one week, about 3x normal) listing biggest tasks, models, connectors and fixes with savings | pULHlDNvmd4, last section | Synthex |
| 13 | Realistic relight, background swap and B-roll via a generation connector (Higgsfield with Seedance) on talking-head footage | tHhlKXpJEHE, final section | none: AI-generated imagery conflicts with Synthex real-images-only rule |
| 14 | Turn a custom artifact (such as a skill's workflow) into a desktop app that runs Claude on the user's own subscription, with a chosen model and effort per step (small model to sort, larger to write) | s5QNBNHzFEw, first section | Synthex (internal tools) |
| 15 | Review the global CLAUDE.md and memory index in the side panel and fix wrong or stale notes; a scheduled "dream" skill reviews recent chats, updates memory, and shows an undoable review page | s5QNBNHzFEw, second section | Synthex, all projects |
| 16 | Projects with a manager chat that starts and tracks many threads, shared project memory, scheduled tasks inside the project, pinned dashboards; can run in the cloud with the laptop closed | s5QNBNHzFEw, middle | Synthex, Unite-Group |
| 17 | Skills shipped over MCP: a connector carries the vendor's own usage guide so the agent stops guessing and burns fewer tokens; he names Shopify, HubSpot and Atlassian as early ones | s5QNBNHzFEw, middle | Synthex, RestoreAssist |
| 18 | A status theme that changes the chat background as context fills (sunny under 250k tokens, cloudy under 400k, rainy above), a visible cue matching our context ceiling | s5QNBNHzFEw, late middle | none (Phill's tooling) |
| 19 | Project instructions follow five parts (what the project is for, where threads start, which skills to use and when, what feedback to save to memory, guardrails with the reason); name which steps run in the cloud and which on the local machine so the manager does not guess | 7xobCdCPdlU, middle (about 55-75%) | Synthex, Unite-Group |
| 20 | Tell the manager how to behave in plain rules (at most two threads at once, propose threads and wait for go-ahead, report only when something finishes or is blocked) | 7xobCdCPdlU, middle (about 60%) | Synthex, Unite-Group |
| 21 | Split context into static uploaded files (offers, ideal customer, sales process, design guidelines) for cloud runs, and a linked local folder for live files; know that uploads go stale | 7xobCdCPdlU, middle (about 65-70%) | Synthex, CARSI |
| 22 | A scheduled research task writes to one pinned dashboard and updates that same dashboard each run; show only what is checked daily or it stops being read | 7xobCdCPdlU, end (about 85-95%) | Synthex (daily marketing brief), Unite-Group |
| 23 | Split a many-step job (cut audio, transcribe, research, visuals) into parallel threads reporting to one manager; he claims 10 hours became 2-3 | 7xobCdCPdlU, opening-middle (about 30-40%) | Synthex (film production) |
| 24 | Limit project memory to feedback you name in advance, because auto-saved notes drift off topic; check memory is switched on | 7xobCdCPdlU, middle (about 65%) | Synthex, all |

Repeats #16 (manager chat with threads, shared memory, schedules, pinned dashboards, cloud with laptop closed): 7xobCdCPdlU describes the same feature in more depth.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Whisper (large-v3-turbo) | Local transcription | UNVERIFIED for "large-v3-turbo"; repo https://github.com/openai/whisper opened this task shows MIT licence, turbo name not seen in extract |
| HyperFrames, Remotion | Video preview/build | UNVERIFIED |
| Claude Fable 5.2, Opus | Design / editing models | VERIFIED listed on https://platform.claude.com/docs/en/about-claude/pricing (Fable 5.2 $8 in / $40 out per MTok; Opus 5.5 $4 / $20) |
| Impeccable, Refero Styles, Lapa Ninja, 21st.dev, Fontshare | Design audit and references | UNVERIFIED |
| Higgsfield connector (Seedance, GPT Image) | Image/video generation | UNVERIFIED; NOTE: Synthex rule real-images-only forbids ungrounded generation, so not applicable as-is |
| Claude apps (install artifact as desktop app) | Artifacts as standalone apps using own subscription, connectors and local files | UNVERIFIED (creator statement) |
| Claude Projects with manager agent | Many threads, shared memory, schedules, pinned artifacts | UNVERIFIED (creator statement) |
| Skills over MCP (Shopify, HubSpot, Atlassian named) | Connector-supplied usage guides | UNVERIFIED (creator statement) |
| Claude meetings (Google Meet, Team and Enterprise only) | Joins calls, notes, action items | UNVERIFIED (creator statement) |
| Custom themes plugin (38 themes) | Per-chat look and sound; his own free "Dream" skill and context-fill theme | UNVERIFIED (creator statement; his downloads sit behind a description link) |
| Claude Projects library, custom view tab, per-project usage tab and pause (7xobCdCPdlU) | Project file library, pinned artifact tab, token use per thread | UNVERIFIED (creator statement; he cites Anthropic's projects guide at code.claude.com/docs/en/claude-projects, not opened) |
| Google Drive file or folder as project context | Team-plan collaboration in the cloud | UNVERIFIED (creator statement; Team plan only for now) |
| Ben AI "Claude Projects Setup Pack", AI Accelerator, agency | His free template and paid offers | UNVERIFIED, sponsor claim (own-product promotion) |

## Claims to check
- Projects feature (7xobCdCPdlU): rolling out over recent weeks, not in every country; cloud workspace by default; up to 1,000 files per upload; threads can run local or cloud; Google Drive linking for Team plans with wider release promised. All UNVERIFIED creator statements.
- Video editing job cut from up to 10 hours to 2-3 hours with parallel threads: UNVERIFIED, his own figure.
- Says he built two $1M ARR AI businesses: UNVERIFIED.
- "Saved thousands of dollars" with the budget mod: UNVERIFIED.
- Estimator trained on about 450 tasks, accurate on low/medium/high effort: UNVERIFIED.
- Anthropic recommends measuring cost per completed task: UNVERIFIED.
- Claude apps run Claude on the user's own subscription with no API key; need online sign-in; Team plans need an owner to enable full access: UNVERIFIED (check the vendor's own page before building on it).
- Projects manager agent runs in the cloud, schedules live in projects; skills over MCP on by default for Pro, Max and Ultra, admin switch for Team and Enterprise; Claude meetings only on Team and Enterprise and Google Meet: all UNVERIFIED release claims.
- Context-fill thresholds in his theme (250k and 400k tokens) are his own choice, not a vendor figure.

## Not adopted
- Paid AI Accelerator, agency and setup-pack upsells in 7xobCdCPdlU: promotion; the five-part instruction outline is reusable without the pack.
- Cloud-only threads for work touching client data or credentials: keep those local until a data-handling review says otherwise.
- Higgsfield image/video generation: conflicts with Synthex real-images-only rule.
- Paid community/accelerator upsell content.
- Claude meetings (Team plan, Google Meet) and cosmetic chat themes: not a fit for Synthex now; revisit only if a Team plan is adopted.
- Thumbnail Studio app using an image-generation connector: not adopted, AI-made brand imagery conflicts with real-images-only.
