# Q3/Q4 – Group findings across all three members

Sources: `karim/Q3_agent_log_karim.md` (Karim), `marjan/Q3_pilot_report_marjan.md` (Marjan), `yasaman/Q3_setup_pilot_report_yasaman.md` + `yasaman/Q3_agent_log_yasaman.md` (Yasaman), `m1_main_run/logs/` (group main run M1, performed by Yasaman). Every row cites who observed it. Where a claim rests on one person's interpretation, it says so.

## Overview

| | Karim | Marjan | Yasaman |
|---|---|---|---|
| Computer | MSI Thin 15, 16 GB RAM, RTX 4050 6 GB, Windows | MacBook Air M1, 8 GB unified memory | HP ZBook Fury, 32 GB RAM (WSL 15 GiB), RTX A3000 6 GB, Windows + WSL2 |
| Ollama / extension | – / – | 0.40.19 / 0.0.14 | 0.40.14 / 0.0.14 |
| Agent models | qwen2.5-coder:7b, llama3.2:1b | qwen2.5:1.5b, qwen3.5:4b, llama3.2:latest, qwen3.5:0.8b | qwen3:4b (qwen3:8b only tested in terminal) |
| Files created by the agent | None (code only in chat; Karim saved it by hand) | None | `hello.py` (pilot 1b, correct), `classify_reports.py` (M1, SyntaxError) |
| Commands run by the agent | None | None (failed tool calls) | Yes, from M1 after reload (exit 127, 1, 1, 1) |
| Working classifier | No | No | No |

**Overall result:** 3 computers, 7 different agent models, 0 working classifiers. Accuracy against `Q3_ground_truth.md` could not be computed for any agent output.

## Cross-cutting findings

### 1. The IDE's own instructions take up most of the context
- Yasaman: each Agent-mode request carried ~16,800–20,000 tokens before and around the user's prompt. It overflowed the default context, forced reloads, and once pushed the model partly onto the CPU (~2 tok/s).
- Marjan: a request of 32,805 tokens exceeded qwen2.5:1.5b's 32K context. VS Code said the system messages and tool definitions alone exceeded the budget. Disabling optional tools did not help.
- Yasaman M1: a silent context shift discarded 11,773 tokens during one turn, most likely including the task and the constraints.
- Karim (his interpretation): llama3.2:1b "seems to have forgotten the original prompt" and treated each prompt as a new application. This fits a context problem, but it is not verified from logs.

**Implication:** small local models fail at agent mode partly because of the agent harness itself, not only because of model quality.

### 2. Tool calling is the weakest link
- Karim: qwen2.5-coder:7b printed tool calls as JSON text instead of executing them (3 new chats, same result). llama3.2:1b only wrote code in the chat.
- Marjan: qwen3.5:0.8b reached tool calling but failed ("Edit File failed", a terminal call missing the command field).
- Yasaman: qwen3:4b could create files and run commands, but the first run returned no output ("Terminal is no longer available").

**Implication:** "the model can write code" (it could, in the chat and through Python) is different from "the model can act as an agent". Marjan showed the same contrast directly: qwen2.5:1.5b worked through `LLMcalls.py` but not in Agent mode.

### 3. Agent claims are not evidence
- Yasaman: two reported successes that never happened. Pilot 1b was very likely fabricated. M1 was proven false: the run had no exit code and no output, but the agent said "executed successfully… summary.csv generated". The tool record still said `success: true`.
- Marjan: "A processing status or attempted tool call does not prove that the requested file was created."
- Karim: llama3.2:1b claimed the script had no error handling, although it did.

**Implication:** every claim needs an independent check (file system, terminal output, logs). That verification time belongs in any productivity measurement (link to Q5).

### 4. Generated code was wrong in ways that are easy to miss
- Karim: Ollama functions that do not exist, JSON instead of CSV, categories missing, and code that wrote summaries of Copilot sessions to `.copilot/session-state` (outside the project; generated, never run).
- Yasaman: a SyntaxError on line 27 from the start, `eval()` on model output (a security risk), a bare `except:` that would hide every error as "unknown", the CSV in the wrong folder, and labels (bugs/questions/petitions) that do not match ours.

### 5. Constraints in a prompt are not controls
- Yasaman: "ask before running terminal commands" was followed for 2 runs, then broken (3 runs + 2 edits without asking). No permission prompt appeared for sandboxed runs. Keep/Undo appeared only after files were changed.
- Karim and Marjan: not testable, because their agents never got as far as acting.

### 6. Hardware is a hard limit
- Marjan: qwen3.5:4b failed with Metal "Insufficient Memory". llama3.2:latest froze the whole Mac, which had to be restarted.
- Yasaman: 6 GB VRAM. KV-cache quantisation was needed to fit (26 → 36/37 layers on the GPU). Generation stayed at ~4–5 tok/s, and M1 generated ~20,500 tokens in 90 min.
- Karim (his interpretation): local hardware would make code generation slow, even before review time is counted.

### 7. Non-determinism
- Marjan: qwen2.5:1.5b classified the same report as `bug`, then `feature` (expected: bug).
- Yasaman: the agent model samples with temp 0.6, so a re-run could produce different code. One run is an observation, not a measurement.

### 8. Setup effort and the user interface
- Yasaman: installing the extension in WSL, finding the Local harness only through an error message, resetting the sudo password, installing sandbox dependencies, a VS Code prompt about missing sandbox dependencies although they were installed, and a UI showing "262K" context while the real context was 21,504–23,552.
- Karim: "the setting up was very easy". This differs from Yasaman's experience. A likely reason is that Windows without WSL avoids the WSL steps, but that is an assumption.

## Where we disagree or are unsure
- **Would a stronger model fix it?** Karim believes a model such as Claude could "produce sophisticated code right inside the IDE". We did not test that. In our data, a larger local model did not help (Marjan: qwen3.5:4b ran out of memory). Treat it as a hypothesis.
- **Did any agent read files outside the project?** No evidence. Karim's out-of-scope behaviour was generated code that never ran. Yasaman's brief "terminal content in the chat" around 16:50 is not in the session record.

## For Q4 (quality, speed, setup effort) – one line each
- **Quality:** 0 working classifiers. Code errors in every output that reached code, plus fabricated success claims.
- **Speed:** ~4–5 tok/s on 6 GB VRAM; 90 min without a working 41-line script; one Mac frozen.
- **Setup effort:** high for WSL and for the Mac's memory limits, low for Karim's install; context and tool budgets were the hidden cost for everyone.
