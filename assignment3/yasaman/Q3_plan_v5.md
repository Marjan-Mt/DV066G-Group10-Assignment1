# Assignment 3 – Plan for Q3 (v5.2)

**Group 10:** Yasaman, Karim, Marjan · **Deadline:** 6 Dec 2026 · **Status:** plan as of 1 Dec, **historical**, not changed afterwards. Translated from Swedish on 2 Dec. The content is unchanged except for this status box.

**Outcome (2 Dec):** The agent model was qwen3:4b. The main run M1 (the group's shared prompt + 7 constraints, performed by Yasaman) produced no working classifier and no CSV. The script had a SyntaxError from the start, the agent made one proven false claim ("executed successfully"), and it ran 3 commands and made 2 edits without asking. Marjan tested 4 models on a Mac and Karim 2 models on Windows; in neither case did the agent produce files. Steps 5–6 below were therefore not carried out. See `README.md` (Assignment 3), `../Q3_group_findings.md` and `Q3_setup_pilot_report_yasaman.md` section 7c.

**Plan vs. outcome (input for the reflection):** the plan said "review the code before it is run" and "never run agent-generated code without reading it first". In M1 the agent ran the code itself in the sandbox without asking, and Keep/Undo appeared only after the file had already been changed. The rule could not be enforced with the controls the IDE provided.

## What Q3 requires (according to the assignment text)

1. A GitHub link (the same repo as A1/A2).
2. An AI agent in VS Code (an open-source model via Ollama) creates a Python project that reads reports in a folder, classifies them as **bug / question / feature** with an LLM, and saves a **CSV in the same folder**.
3. **Screenshots** of the integration, taken along the way and uploaded to the repo.
4. A **reflection** on what works well (and what does not) with an integrated coding agent.

The code and the quality of the classification are **not** assessed. The focus is the integration.

## Models

| Role | Model | Why |
|---|---|---|
| Coding agent in VS Code (AI4SE) | **Not decided.** Candidates: qwen3:4b (359d7dd4bcda), llama3.2:1b (baf6a787fdff) | qwen3:4b fitted on the GPU in the terminal but failed in Agent mode in VS Code (pilot 1). llama3.2:1b made no tool calls for Karim either (see screenshots). To be chosen after the feasibility test below. |
| Classifier in the program (SE4AI) | gemma3:1b | Worked as a judge in A2 and was already installed. |

Record the models' digests (`ollama list`).

## Setup test (Yasaman, 29 Nov) – done

The same prompt via `ollama run` in VS Code's built-in terminal (WSL), not via the agent: *"Write a Python function that reads all .txt files in a folder."* (`--verbose`). HP ZBook, RTX A3000 6 GB, WSL2, Ollama 0.40.14.

| Test | Model / setting | CPU/GPU | Eval rate | Tokens | Total time | Observation |
|---|---|---|---|---|---|---|
| 1 | qwen3:8b, default | 30/70 | 5.04 tok/s | 2,582 | 8 min 58 s | Does not fit on the GPU (6.0 GB). Long thinking. Wrote `Import os.` (invalid Python) in its reasoning. |
| 2 | qwen3:4b, `--think=false` | 100% GPU | 9.53 tok/s | 2,899 | 5 min 14 s | No "Thinking…" header, but the model still reasoned at length in the answer itself. |
| 3 | qwen3:4b, `/no_think` in the prompt | 100% GPU | – | – | stopped | Interpreted `/no_think` as a folder name, not as an instruction. Stopped manually. |

**Decision (29 Nov):** qwen3:4b. Speed almost doubled, but total time fell by only ~40% because the model wrote more tokens. The bottleneck is now how much the model "talks", not the hardware. In VS Code the context became larger (12,288 tokens in Ask mode, 21,504 in Agent mode), and the model ended up partly on the CPU (6% and 24%); see the status below.

Input for Q4 (speed, setup) and Q2 (the tag "qwen3:4b" does not say which version, so the digest is needed).

## Status so far (1 Dec)

Details: `Q3_setup_pilot_report_yasaman.md`, screenshots 01–18.

### Yasaman (qwen3:4b, WSL2, Ollama extension 0.0.14, harness "Local")

| Test | Mode | Result |
|---|---|---|
| Classification of one report (30 Nov 22:49) | Ask | Answered `bug` correctly. 6% CPU / 94% GPU, context 12,288. |
| Pilot 1: create and run `hello.py` (30 Nov 22:58) | **Agent** | **Failed.** No files, no tool calls, no permission prompts. Stopped after ≥ 10 min 53 s. 24% CPU / 76% GPU, context 21,504. Cause unknown; logs not checked yet. |
| Pilot 2: same task (30 Nov 23:14) | Ask | Correct code in ~60 s, but Ask mode does not create or run files. |

Setup obstacles: VS Code must run in WSL, the Ollama extension must be installed there, and the harness must be **Local** (the Copilot harness gives "BYOK models aren't supported in remote Copilot sessions").

### Karim (Windows, no WSL, harness "Copilot", "Manual permissions")

Source: Karim's screenshots. `ollama list`: qwen2.5-coder:7b (dae161e27b0e), llama3.2:1b (baf6a787fdff), gemma3:1b (97558784bdc9). The last two have the same digests as Yasaman's.

| Model / mode | Result |
|---|---|
| qwen2.5-coder:7b, Plan and Interactive, 33K context | Wrote tool calls as **plain text** in the chat instead of executing them: `create_and_run_task` (create a venv in `...\Assignment 3`) and `rename_chat` (repeated after "go on"). No files were created. |
| llama3.2:1b, Interactive, 131K context | Answered in ~3 min, with code as **code blocks in the chat**. Even when Karim asked "can you add that to the main.py file?", only code in the chat came back: no visible file tool, no permission prompt. Karim saved the code in `main.py` himself. The code imports APIs that probably do not exist (`ollama_client.OllamaClient`, `ollama.classify`, `ollama.tool_info`) and writes JSON to a `.csv` file. The model's explanation says error handling is missing, although the code has `try/except`. |
| llama3.2:1b, follow-up | The generated code would create the folder and write `session_summary.csv` in `C:/Users/<user>/.copilot/session-state`, **outside the workspace**. The code also contains `rename_chat(..., automatic=True, silent=True)`. Hypothesis (not verified): the model confuses VS Code's internal tool instructions with the user's task. Karim did not run the code. |
| llama3.2:1b, "give me the whole file" (14:48) | Repetition loop (`save_tool_info` / `list_sessions` / `tool_info`). |

**Conclusion:** none of the two environments and three models has so far produced working agent behaviour (files created or commands run through tools).
**Note:** Karim's first prompt differed from the shared one (it mentioned gemma3:1b and provided a `call_ollama_chat` function). Later attempts used the shared prompt.
**Privacy:** the screenshots show a Windows username and path. Decide whether to mask them before the repo is made public.

### Marjan
No material yet. Yasaman will follow up.

### Feasibility test before the main run (Yasaman, time-boxed, one change at a time)

| Priority | Action |
|---|---|
| P0 | Check VS Code Output (Ollama / Chat) and `journalctl -u ollama` for pilot 1 |
| P1 | `OLLAMA_FLASH_ATTENTION=1`, run pilot 1 again |
| P1 | Then `OLLAMA_KV_CACHE_TYPE=q8_0`, run pilot 1 again |
| P2 | Another tool-capable model on Yasaman's computer (Karim's environment gave no agent behaviour) |

If no Agent environment works: document the failure and **ask the teacher before** using Ask mode as a substitute.

## Steps

| # | What | Who | When |
|---|---|---|---|
| 1 | ~~Setup test in the terminal~~ **done** (see above) | Yasaman | Sun 29 Nov ✓ |
| 1b | ✓ **VS Code setup** (done 30 Nov, see status above): VS Code in WSL (own Ubuntu for the course) ✓ · Ollama extension installed ✓ · create `assignment3/classifier/` (the agent's workspace with `LLMcalls.py` and `reports/`; the plan and screenshots are outside it, in `assignment3/`) in a separate branch, commit the current state, open **only** `assignment3/classifier/` in VS Code · select qwen3:4b in the Ollama chat · check that the agent can create files **✗ (pilot 1, see 3b)** · short "recipe" for the group (when an environment works) | Yasaman | Sun–Mon |
| 2 | Reports in `assignment3/classifier/reports/`: Yasaman 01–03 ✓, Karim 04–08 ✓ (8 in total), Marjan optional. **Ground truth is set before the run** (`Q3_ground_truth.md`) and not changed afterwards. 04 is deliberately ambiguous. | All | Tue 1 Dec |
| 3 | ✓ `LLMcalls.py` in the project folder (NB: 737 B vs. 968 B for the A2 version; check that it is the right version) | Yasaman | Mon 30 Nov ✓ |
| 3b | **Feasibility test** (see above) + answer from Karim → choose agent model and environment | Yasaman, Karim | Tue 1 Dec |
| 4 | **Run the agent** with the shared first prompt (below). Log and take screenshots along the way. | Whoever has a working Agent environment | Wed 2 Dec |
| 5 | Review the code **before** it is run, then run it on the reports, save the CSV, compare with the ground truth | Same person | Wed 2 Dec |
| 6 | Optional: 2–3 follow-up prompts (e.g. a `--model` argument, a unit test) to see how the agent changes existing code | Yasaman | Thu 3 Dec |
| 7 | Write the Q3 reflection, Q4 and Q5 from the log | All | Thu–Fri |
| 8 | Publish the repo, final review, submit | All | Fri–Sat |

## Shared first prompt

> Create a Python project that goes through reports in a folder and classifies them as bugs, questions, or petitions for new features. In order to classify them, the project should call an LLM through Ollama. Once each report is labelled, a CSV summary should be saved in the same folder as the reports. You may reuse the functions in the existing LLMcalls.py file in this folder, or create the implementation from scratch.

## What we log (`Q3_agent_log_<name>.md`, one per person who runs the agent)

- Time from the first prompt to a working program.
- Every prompt we send and what the agent did (created/changed files, ran commands, asked for permission).
- Errors and hallucinations, and whether the agent fixed them itself.
- **Every manual change we make** (nothing is fixed silently).
- Setup problems and response times (input for Q4).
- `git diff` after every agent step (shows exactly what the agent changed).
- Response time in the agent compared with the terminal baseline (~9.5 tok/s): the difference shows the cost of the integration.

## Screenshots (at least)

Extension installed · model selection · first prompt · agent creates files · permission dialog (if shown) · an error/hallucination (if it happens) · the program runs · the CSV.

## What the reflection should answer

- What worked **well** with the agent sitting in the IDE (reading the folder, creating/editing files, running the terminal) compared with copying from a chatbot?
- What worked badly (quality, speed, setup)?
- How much did we have to intervene?

## Out of scope (only if time allows)

Comparison of several classifier models, repeated runs, accuracy/recall. Not necessary for Q3, Q4 or Q5. A detailed version is in `Q3_experiment_plan_v4.md` (not in the repo).

## Rules

- The classifier is written by the **IDE agent**, not by ChatGPT or another external AI (see the course page on academic integrity).
- Failures are valid results; document them.
- Never run agent-generated code without reading it first.
- Manual fixes are reported as ours, not as the agent's.
