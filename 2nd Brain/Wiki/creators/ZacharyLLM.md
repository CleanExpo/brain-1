---
type: creator-intel
handle: ZacharyLLM
name: Zachary Huang
channel_id: UCfFEE8vgtFJITrQuLQFgucA
youtube: https://www.youtube.com/@ZacharyLLM
x: "ZacharyHuang12 (candidate, UNVERIFIED; matches creator name, found as a link on the channel page)"
read: 2026-12-15
videos_read: 5
---

# Zachary Huang (@ZacharyLLM)

**Who:** Creator of long animated explainer videos that teach technical topics through one running story (Sam the coder, Amy the artist and boss, Ben who breaks things). Nothing else about him is established from the videos.
**Focus:** Linear algebra, LLM architectures, system design explained visually.
**Useful for Synthex:** Low. Strong teaching format worth borrowing for CARSI course design; the system-design video has useful resilience concepts for RestoreAssist; little on marketing.

## Videos read
All three crawled at 60,000 chars. Because of size (about 140k chars), a delegated reader agent produced the outline; I did not read the raw text myself. The LLM-architectures video transcript was cut off at the 60,000-character limit (about the first 55 percent); the mixture-of-experts section, the frontier section and the recap are NOT covered. The other two were read to the end.
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12 (latest video 2026-12-02; exact dates not captured) | Give Me 1 Hour, I'll Make Linear Algebra Click Forever | https://www.youtube.com/watch?v=ELhK4LxsOE4 | Exa crawl, full transcript (via reader agent) |
| 2026-12 | Give Me 2 Hours, I'll Make LLM Architectures Click Forever | https://www.youtube.com/watch?v=CRHeytFA65g | Exa crawl, first ~55 percent only (truncated at limit) |
| 2026-12 | Give Me 44 Minutes, I'll Make System Design Click Forever | https://www.youtube.com/watch?v=AhPWujejHCs | Exa crawl, full transcript (via reader agent) |
| 2026-12-08 | Give Me 27 Minutes, I'll Make CI/CD Click Forever | https://www.youtube.com/watch?v=ySw7u7Zn_P4 | Exa crawl at 60000-char limit, full transcript (about 21k chars) |
| 2026-12-14 | Give Me 100 Minutes, I'll Make Machine Learning Click Forever | https://www.youtube.com/watch?v=wWN7qePyL5k | Exa crawl 2026-12-15, partial (cut at 60k request; the crawl returned only about the first 39.7k characters, ending inside the support vector machine section at roughly 45 of 99 minutes). Not covered: the rest of classification (k-NN, Naive Bayes, precision/recall/ROC), clustering, PCA, neural networks and the "which model when" recap, except their chapter titles in the description. |

## Practices worth copying
Positions are rough fractions of each video.
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Teach through one running scenario: each concept enters as a feature request, a naive or wrong first try by the "breaker" character, a visible failure, then the concept as the fix. | all three; AhPWujejHCs, pattern is outage, naive fix, new box | CARSI (training), RestoreAssist onboarding |
| 2 | Open with a hook that names the pain and says "that's not your fault", then give a short plan of parts, each answering one question. | all three, first ~2 percent | CARSI course outlines, Synthex video hooks |
| 3 | Reassurance and plain-words restatement after every formula or term ("X is just..."); show the textbook term beside what it does. | ELhK4LxsOE4, throughout | CARSI |
| 4 | Foreshadow at part boundaries and finish with a one-page recap map and a "now break it" failure drill. | ELhK4LxsOE4, ~28/55/80 percent and end; AhPWujejHCs, end | CARSI |
| 5 | Keep one recurring counter that is recomputed after every fix (e.g. how many conversations fit on the GPU) so progress is visible. | CRHeytFA65g, throughout first half | CARSI (e.g. drying-time or equipment-count examples) |
| 6 | Resilience checklist for a field app that retries on bad networks: cache-aside with invalidate-on-write plus a TTL; queue slow jobs and expect duplicate delivery; retries only with timeout, exponential backoff and jitter on safe-to-repeat calls; idempotency by upsert or client-generated key; rate limit at the front; circuit breaker with graceful degradation. | AhPWujejHCs, ~35-90 percent | RestoreAssist (offline submissions), Synthex pipelines |
| 7 | Monitor four golden signals and P99, not averages. | AhPWujejHCs, ~90 percent | RestoreAssist |
| 8 | Put a unit test on every pure function and have the CI server run it on every push and pull request, so checking never depends on someone remembering. | ySw7u7Zn_P4, ~15-35 percent | Unite-Group, Synthex, RestoreAssist (matches the existing CI-green-on-exact-SHA rule) |
| 9 | Chain deploy to test so a red test skips the release; do not let the host publish straight from the main branch in parallel with CI (the check and the publish must be connected). | ySw7u7Zn_P4, ~50-65 percent | Synthex, CARSI, RestoreAssist (Vercel or Pages deploy wiring) |
| 10 | Protect main with pull requests plus a required status check, and run the deploy job only on push, not on pull request events. | ySw7u7Zn_P4, ~70-85 percent | Unite-Group, Synthex |
| 11 | Rollback is just another change: revert the merged pull request and let the same pipeline test and redeploy it. Add an end-to-end browser test for what unit tests miss (a renamed function left in the page). | ySw7u7Zn_P4, ~90-100 percent | RestoreAssist, Synthex |
| 12 | Never judge a model on the data it trained on; hold back a test set, choose settings by cross-validation (rotating five slices), and open the test set once at the end. Choosing the best of many settings on the test set quietly trains on it. | https://www.youtube.com/watch?v=wWN7qePyL5k (about 18-27 minutes, overfitting to cross-validation) | Synthex (any campaign or lead-scoring forecast) |
| 13 | Start with the flat-average baseline and compare every model against it (the line cut a typical miss from 16 to about 4 minutes). Repeats Better Stack #4 in the creator-intel set; new to this page. | wWN7qePyL5k (about 8-17 minutes) | Synthex (campaign forecasts) |
| 14 | Feature engineering: turn yes/no facts into 0/1 columns and encode cyclical values such as hour of day as two clock columns so 11pm and midnight sit side by side; better input columns beat a fancier model. | wWN7qePyL5k (about 12-17 minutes) | Synthex (send-time and seasonality in campaign data) |
| 15 | Diagnose before fixing: a model that misses the same way every time (bias) needs more flexibility or chained small models (boosting); one that jumps around between samples (variance) needs averaging (random forest) or a penalty (ridge/lasso). For plain tables of numbers, gradient-boosted trees are the usual first model to beat. | wWN7qePyL5k (about 17-43 minutes) | Synthex (marketing data tables); CARSI (as a worked teaching example) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Godot, Learn OpenGL, NumPy, LAPACK, Redis, Amazon S3, Stripe idempotency keys, Google SRE book | Real-world anchors for the concepts | UNVERIFIED |
| GPT-2, Llama 3.1 8B, DeepSeek, Kimi, Qwen, Gemma, GLM, MiniMax, Mistral, Nemotron, NVIDIA H100 | Models and hardware used as teaching examples | UNVERIFIED |
| scikit-learn, XGBoost, Optuna, Kaggle | ML library, boosting library, tuning framework, competition site named in the ML video | UNVERIFIED (creator statement) |
| His Manning book "Crack Any Codebase with AI" | Promoted in the description | UNVERIFIED, self-promotion |
| GitHub Actions, GitHub Pages, actions/checkout, actions/setup-node (Node 22), node --test runner, YAML workflow file | CI/CD teaching example | UNVERIFIED (creator statement) |

Teaching format in the ML video (Sam the dumpling-app owner, Amy, Ben) repeats #1-#3: running scenario, "don't worry, X is just..." restatements, a hook naming the confusion.

## Claims to check
- ML video, all UNVERIFIED (creator statements): in 2015 Kaggle's blog showed 29 winning solutions, 17 using XGBoost versus 11 using deep neural nets; a 2022 paper found tree-based models still beat deep learning on medium-sized tables; Breiman (2001) found random forests always better than plain bagging in his tests; a 2012 paper shows random search beats grid search; scikit-learn's guide calls choosing settings on the test set overfitting. All figures in the dumpling-delivery example (RMSE 16 to 4 minutes, etc.) are illustrative.
- Kimi "K3" at 2.8 trillion parameters with 104 billion active; DeepSeek "V4" cache at about 10 percent of the previous model at 1 million tokens; FlashAttention 7.6 times faster; Llama 3.1 8B at 131 KB cache per token: UNVERIFIED, not relevant enough to check.
- System-design numbers (200 ms latency, 500 requests a second, index cutting a query from 2 s to 4 ms): illustrative teaching figures, UNVERIFIED.

- GitHub Actions is free on standard runners for public repositories (his statement; private-repo limits not discussed): UNVERIFIED. Matters for the Actions quota guard.

## Not adopted
- Continuous deployment with no human approval (his example is a toy site): Unite-Group release gates keep human merge authority.
- The technical content on attention, linear algebra and sharding in depth: not applicable to marketing work.
- ML video: model mathematics (gradient descent, SVM kernels, clustering, PCA, neural networks) in depth; the modelling is not needed for internal marketing operations, and half the video was not read. Book promotion: not needed.
- No facts verified for this creator: no vendor page was useful to Synthex.
