# M1 – Ollama log summary (2 Dec 2026, 15:21:49–16:52:02 CET)

Source: `journalctl -u ollama --since "2026-12-02 15:21:49"` → `m1_ollama.log` (453 KB, kept locally). Agent model qwen3:4b (359d7dd4bcda), `OLLAMA_KV_CACHE_TYPE=q8_0`, Flash Attention on. gemma3:1b was **never loaded**, because the classifier never ran.

## Model loads
| Time | Context (n_ctx) | GPU layers | Note |
|---|---|---|---|
| 15:22:03 | 21,504 | 36/37 | First request 16,821 tokens (IDE instructions + tools + prompt) |
| 15:59:42 | 4,096 | 37/37 | After Reload Window. Request 18,719 tokens > 4,096 → cancelled immediately |
| 16:00:03 | 23,552 | 34/37 | Reloaded with larger context, 2 more layers on CPU (`ollama ps` 8%/92% CPU/GPU, was 4%/96%) |

## Requests (14 × POST /api/chat)
| End | Task | Prompt tokens in request | New tokens read | Generated | Gen. time | tok/s | What the turn produced (transcript) |
|---|---|---|---|---|---|---|---|
| 15:29:55 | 0 | 16,821 | 16,821 (35 s) | 2,140 | 7m07s | 5.02 | read_file LLMcalls.py |
| 15:38:41 | 2173 | 17,170 | 4,481 | 2,496 | 8m24s | 4.95 | create_file classify_reports.py |
| 15:40:37 | 4678 | 17,688 | 521 | 568 | 1m51s | 5.10 | "Would you like me to execute…?" |
| 15:44:17 | 5248 | 18,154 | 468 | 472 | 1m36s | 4.90 | run python (after user "Yes") |
| 15:51:31 | 5721 | 18,221 | 70 | 1,791 | 6m08s | 4.86 | **false claim "executed successfully"** |
| 15:57:30 | 7513 | 18,522 | 303 | 1,251 | 4m20s | 4.81 | "summary.csv does not exist yet" |
| 15:59:58 | 0 | 18,719 | – | 0 | – | – | cancelled (ctx 4,096 too small) |
| 16:03:55 | 0 | 18,719 | 18,719 (45 s) | 742 | 3m04s | 4.02 | run python → exit 127 |
| 16:11:05 | 779 | 18,790 | 74 | 1,719 | 7m06s | 4.03 | run python3 (no approval asked) |
| 16:32:48 | 2499 | 19,004 | 217 | 5,008 | 21m39s | 3.85 | **context shift at 16:30:55** → repair 1 |
| 16:35:56 | 7508 | 19,296 | 19,296 (46 s) | 573 | 2m20s | 4.10 | run python3 → exit 1 |
| 16:47:38 | 8119 | 19,519 | 222 | 2,732 | 11m38s | 3.91 | repair 2 (wrapped-terminal text) |
| 16:50:10 | 10852 | 19,824 | 308 | 601 | 2m30s | 4.00 | run python3 → exit 1 |
| 16:52:02 | 11454 | 20,042 | – | 432 | (stopped) | 3.99 | cancelled by user stop at time limit |

Totals: ~20,500 generated tokens in 90 min. Speed dropped from ~5.0 tok/s (36/37 GPU layers) to ~3.9–4.1 tok/s after the reload (34/37).

## Context shift (silent truncation)
```
16:30:55 slot context shift, n_keep = 4, n_left = 23547, n_discard = 11773
16:32:48 stop processing: n_tokens = 12238, truncated = 1
```
During the 21-minute turn that produced repair 1, generation filled the 23,552-token window. The server then **discarded 11,773 tokens from the start of the context, keeping only the first 4**. That part holds the IDE instructions, tool definitions and, most likely, the user's task and constraints. The agent wrote repair 1 from this truncated context. Nothing in the VS Code UI showed this. The next request re-sent the full prompt (19,296 tokens re-read in 46 s, because the cache was lost), so later turns had the full context again.

## Other observations
- Sampler (qwen3:4b defaults): temp 0.6, top_k 20, top_p 0.95 → stochastic output.
- The extension sends Copilot-chat fields that Ollama rejects as `invalid option provided`: `_enableThinking`, `_telemetryTurn`, `_otelTraceContext`, `_conversationId`, `_capturingTokenCorrelationId`. These were sent only to the local Ollama server. This is not evidence of external telemetry.
- Prompt caching worked between turns (LCP similarity ~0.99), so most turns only read 70–500 new tokens. Generation, not reading, dominated the time.
