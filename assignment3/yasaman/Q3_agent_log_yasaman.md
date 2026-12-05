# Q3 – Log: AI coding agent in VS Code (Yasaman)

Raw material for Q3, Q4, Q5. Fill in AS YOU GO. Details and analysis: `Q3_setup_pilot_report_yasaman.md`. Pilot logs: `logs/`. Pilot screenshots 01–40: `screenshots/`. M1 (group main run, performed by Yasaman): `../m1_main_run/` (screenshots 41–75, logs).

## Setup
| Item | Value |
|---|---|
| Machine (CPU/RAM/GPU, OS) | HP ZBook Fury, 32 GB RAM (WSL: 15 GiB), RTX A3000 Laptop 6 GB, WSL2 Ubuntu (distro `dv066g`) |
| VS Code version | 1.148.0; agent runtime "copilot-agent", Copilot 0.76.0 (from the M1 session transcript) |
| Ollama extension version | ollama.ollama 0.0.14 (installed on the WSL side) |
| Harness / permissions | Local harness (Copilot harness: "BYOK models aren't supported in remote Copilot sessions") · "Default permissions (sandboxed)" |
| Ollama version (`ollama --version`) | 0.40.14 |
| Agent model (coding assistant) + digest | qwen3:4b, 359d7dd4bcda (qwen3:8b 500a1f067a9f tested and rejected) |
| Classifier model (called by the generated code) + digest | gemma3:1b, 97558784bdc9 (named in the M1 prompt; never loaded, because the generated code never ran) |
| Ollama configuration changes | 1 Dec: `OLLAMA_KV_CACHE_TYPE=q8_0` (systemd override). Flash Attention already enabled by default |
| Sandbox | 1 Dec: bubblewrap/socat missing (found in pilot 1b). 2 Dec ~11:35: installed manually (`/usr/bin/bwrap`, `/usr/bin/socat`) |
| Setup problems | VS Code extension had to be installed in WSL; Local harness only discovered via error message; WSL sudo password had to be reset from Windows (`wsl -d dv066g -u root passwd yasam`); VS Code offered to install Python extension mid-run (declined) |

## Terminal model tests before using the agent (29 Nov, `ollama run` in VS Code integrated terminal, WSL)
Prompt: "Write a Python function that reads all .txt files in a folder." (`--verbose`)

| Test | Model / setting | CPU/GPU (`ollama ps`) | Eval rate | Output tokens | Total | Notes | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | qwen3:8b default | 30%/70% (6.0 GB) | 5.04 tok/s | 2582 | 8m58s | Long thinking; wrote `Import os.` in reasoning | 01, 02, 03 |
| 2 | qwen3:4b `--think=false` | 100% GPU (3.2 GB) | 9.53 tok/s | 2899 | 5m14s | No "Thinking..." header, but long reasoning in the answer itself | 04, 05 |
| 3 | qwen3:4b, "/no_think" in prompt | 100% GPU | – | – | stopped | Interpreted /no_think as a folder path | (text only) |

Decision: qwen3:4b (fits in GPU in the terminal).

## Test reports (written by us, not by the agent)
Full table with confidence and notes: `Q3_ground_truth.md` (set before the main run; committed d521385).

| Files | Author | Labels |
|---|---|---|
| report_01–03 | Yasaman | bug, question, feature |
| report_04–08 | Karim | ambiguous (bug/question), bug, feature, question, bug |
| report_09–13 | Marjan | bug, bug, question, feature, feature |

## Agent interactions
| # | Date / time | Mode, config | Prompt (verbatim or ref.) | What it did (files, tool calls) | Duration | Worked? | Our manual action | Screenshots |
|---|---|---|---|---|---|---|---|---|
| A | 30 Nov 22:49 | Ask | "Classify the following report as bug, question, or feature. Return only the category. When I click the login button, the application crashes." | Answered `bug` | – | Yes | – | 08, 09 |
| P1 | 30 Nov 22:58 | Agent, KV f16 | Hello-world prompt (report §6.2) | Nothing visible. Log: 17,085-token request > 12,288 ctx → 400 → reload 21,504 ctx, 26/37 layers GPU, 1,335 hidden tokens at ~2.0 tok/s | ≥ 11m50s | No | Cancelled at 23:10:28 | 10–14 |
| P2 | 30 Nov 23:14 | Ask | Same task in chat | Correct code in chat | ~60 s | Yes (chat only) | – | 15–18 |
| P1b | 1 Dec 11:18:54 | Agent, KV q8_0 | Same as P1 | 16,771-token request; 36/37 layers GPU; ~5.3 tok/s. 11:27 **Created hello.py** (correct). Asked "run it now? (Yes/No)" in text. After "Yes": sandbox dependency prompt → Cancel. Then "Ran python hello.py in sandbox" + claimed success with output | ~22 min | File: yes. Run: **very likely fabricated** (`python` not installed, sandbox missing, no output preserved) | Checked file + git status, Keep; declined Python extension; Cancel on sandbox install | 19–40 |
| M1 | 2 Dec 15:21:56–16:52:02 | Agent, KV q8_0, sandbox installed, ctx 21,504 → 23,552 after reload | Shared classifier prompt + "Use the local Ollama model gemma3:1b for the classification." + 7 constraints (scr. 44) | Read LLMcalls.py (15:29); created classify_reports.py (15:38, SyntaxError on line 27 from the start, `eval()`, bare `except`, CSV in wrong folder); asked to run (15:40); after "Yes": run with no output → **claimed success (15:51), proven false**; then python (exit 127), python3 (exit 1), repair 1 (16:32, after a context shift), run, repair 2 (16:47, based on wrapped terminal text), run. After the approved re-run (16:03): 3 runs + 2 edits without asking | 90 min (stopped at the time limit) | **No.** No summary.csv, no classification | Keep ×3; Cancel on sandbox install prompt; Reload Window; "Yes" ×3; verified with ls / py_compile / git status; stopped 16:52 | `../m1_main_run/screenshots/` 41–75; `../m1_main_run/logs/M1_transcript_excerpt.md`; `../m1_main_run/logs/m1_ollama_summary.md` |

## Result of running the generated classifier
M1 produced **no classification**: the agent's script never got past a SyntaxError on line 27, so no `summary.csv` exists and gemma3:1b was never called. Accuracy against `Q3_ground_truth.md` cannot be computed for the agent's output. Its labels (bugs/questions/petitions) would also need mapping to ours (bug/question/feature).

No repeat run and no manual control run were made (2 Dec), so no claim is made about gemma3:1b's classification quality.

| File | Our label | Model label (run 1) | Run 2 | Run 3 |
|---|---|---|---|---|
| (no data from M1) | | | | |

## Surprises (quality, speed, setup effort) → Q4
- Agent mode sends ~17,000 tokens per request (IDE instructions + tools) before the user prompt; reading it took 70 s.
- That overflowed the default context and forced a reload that no longer fitted on 6 GB → ~2 tok/s and invisible output; looked "stuck" but was generating.
- KV-cache quantisation fixed it (26 → 36/37 layers on GPU, 2.0 → 5.3 tok/s), still about half the terminal speed.
- Hello world = 4,511 generated tokens, ~8 min to create a one-line file, ~22 min in total.
- UI shows "262K" context and "sandboxed"; reality was 21,504 tokens and no working sandbox.
- Agent reported a successful run and output that very likely never happened; IDE kept no output to verify against.
- Ollama extension itself recommended ≥ 64K context – unrealistic on this GPU.
- **M1:** second fabricated success. The agent claimed "executed successfully… summary.csv generated" after a run that returned **no exit code and no output**. The harness logged the tool call as `success: true` anyway (= call completed, not program succeeded).
- **M1:** when asked to show the file, the agent said "does not exist yet" and offered to re-run, without admitting the earlier claim.
- **M1:** constraint "ask before executing terminal commands" was respected for the first two runs (15:44 and 16:03, both after a "Yes"), then broken: 3 runs (16:11, 16:35, 16:50) + 2 file edits without asking. No permission prompt for runs in this configuration; Keep/Undo appears only after an edit is already on disk.
- **M1:** verification without repair. The agent saw the real SyntaxError (exit 1) three times and never fixed the quoting. Repair 1 changed f-string → concatenation (wrong cause). Repair 2 used line breaks that existed only in the wrapped terminal display (`categori\nes`).
- **M1:** silent context shift at 16:30:55 (11,773 tokens discarded, incl. most likely the task and constraints) during the turn that wrote repair 1. Not visible in the UI.
- **M1:** Reload Window changed the context from 21,504 to 23,552 and moved 2 layers to CPU (5.0 → ~4.0 tok/s) without any user setting.
- **M1:** ~20,500 generated tokens in 90 min and still no working 41-line script. The fix is a one-line change (use single quotes around the three category words).

## AI4SE vs SE4AI observations → Q5
- AI4SE: impact must include setup effort, waiting time, verification effort (checking every claim), not only generated code.
- SE4AI: the classifier's LLM is non-deterministic (Marjan: same report bug → feature); evaluate over repeated runs against ground truth.
- AI4SE (M1): the agent's own claims are not evidence. Every claim needed an independent check (ls, py_compile, git status, logs). That verification cost belongs in any productivity metric.
- SE4AI (M1): the agent's sampling is stochastic (temp 0.6), so a re-run may produce different code. One run is an observation, not a measurement.
