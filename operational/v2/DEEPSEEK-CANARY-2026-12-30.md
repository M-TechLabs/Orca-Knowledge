# DeepSeek account canary follow-up — 2026-12-30

The owner signed in directly through the shipped local Web Harness UI, in a separate DSH_HOME. The isolated credentials store was confirmed by file metadata only, and the account menu visibly offered Sign out. No credential contents were read, copied, exported, or added to any repository. The normal account profile and existing Orca agents were untouched.

Headless status: the supported per-process account route returned ACCOUNT_SIGN_IN_REQUIRED after the UI sign-in, including a retry with explicit isolated dshHome and the official Messages endpoint. No successful headless model inference occurred. The first failed arm stopped the headless pair. This remains an integration blocker; do not equate web session authentication with headless capability.

Fallback: the already authenticated, isolated Web Harness ran the same two frozen MJobs receipt prompts as CANARY-2026-12-30.md, using the staged two-skill reviewer directory in its isolated default workspace. Exact native UI provider/model was deepseek-account/deepseek-flash (display name DeepSeek-V4.1-Flash), Low effort, Read Only access, teamwork off at initial setup, no Fast switch, fresh session per arm. Two completed turns, one step per turn, no observed tool use. Both started before 19:00 Central (approximately 18:29 and 18:30). No live campaign task, worker, dispatch or setting changed. Model-facing skill catalogue in the UI was not independently enumerated in this follow-up.

| Metric | Baseline | Preflight |
|---|---:|---:|
| Reference payload bytes | 6688 | 925 |
| Uncached input tokens | 13157 | 1952 |
| Cached input tokens | 0 | 9856 |
| Cache write tokens | 0 | 0 |
| Total input tokens | 13157 | 11808 |
| Output tokens | 823 | 754 |
| Total tokens | 13980 | 12562 |
| Cache hit | 0% | 83.5% |
| LLM time (UI rounded) | 3.8s | 3.8s |
| Average TTFT (UI rounded) | 1s | 0.8s |
| Output throughput (UI) | 294 tok/s | 256 tok/s |

Preflight vs baseline: total input -10.25%, uncached input -85.16%, output -8.38%, combined total -10.14%. The larger uncached improvement is confounded by baseline-first cache warming; not an isolated causal or billed-cost estimate. UI-reported LLM duration unchanged at displayed precision, first-token time lower, output throughput lower. No wall-time measurement is asserted. This is one paired Web Harness comparison, not a randomized repeated trial or an Orca dispatch performance measurement.

Informal answer review: both covered six requested audit points. The baseline suggested a retry in its release_unknown discussion despite a read-only audit; optimized answer retained ownership and required evidence without suggesting mutation. No tool calls were observed. No expansion to live agents authorized by these results. Continue holding headless/campaign dispatch promotion until supported auth resolution, independent model-facing discovery and repeat cold/warm benchmarking. Confirm off-peak window for future inference.

No private receipt identifiers, transcripts, account identifiers, credentials, or local paths are stored in this report. Prior evidence remains unchanged in CANARY-2026-12-30.md.
