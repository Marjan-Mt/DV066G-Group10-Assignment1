# Assignment 3 – Setup and Pilot Test Report

**Course:** DV066G – AI Engineering
**Group:** 10
**Performed by:** Yasaman
**Agreed in the group:** shared prompt, constraints, classifier model (gemma3:1b), ground truth (reports 01–13)
**Test dates:** 29 November – 2 December 2026
**Status:** Pilots and main run M1 completed. The agent created files, but produced no working classifier. One fabricated success was proven (M1).

This file is in `assignment3/yasaman/`. Screenshots 01–40 (pilots) are in `yasaman/screenshots/`, and pilot Ollama logs in `yasaman/logs/` (`pilot1_ollama.log`, `pilot1b_ollama.log`). The main run M1 is the group's main run (shared prompt, constraints and ground truth), performed by Yasaman. Its screenshots 41–75 and logs (`M1_transcript_excerpt.md`, `m1_ollama_summary.md`) are in `assignment3/m1_main_run/`.

## 1. Purpose

The purpose of these preliminary tests was to investigate whether a locally deployed open-source LLM could be used as an integrated coding agent in VS Code for Assignment 3.

Before starting the actual implementation, the following aspects were investigated:

- Hardware and resource requirements.
- Model selection.
- Model response time.
- Integration between Ollama and VS Code.
- Differences between standalone model execution, Ask mode and Agent mode.
- The agent's ability to generate code, create files and execute terminal commands.
- Setup difficulties and potential limitations.

These tests were conducted as preparation for Q3 and to collect observations relevant to Q4 and Q5. They are not part of the formal classifier implementation.

## 2. Test environment

### Hardware

| Component | Specification |
|---|---|
| Computer | HP ZBook Fury |
| Physical RAM | 32 GB |
| GPU | NVIDIA RTX A3000 Laptop GPU |
| VRAM | 6 GB (6,144 MiB) |
| NVIDIA driver | 595.95 |
| CUDA version reported by NVIDIA-SMI | 13.2 |

### Software

| Component | Specification |
|---|---|
| Development environment | Visual Studio Code |
| Operating environment | Ubuntu through WSL2 (dedicated distribution for the course) |
| Available WSL memory | 15 GiB |
| Swap | 4 GiB |
| Ollama version | 0.40.14 |
| VS Code extension | ollama.ollama@0.0.14 |
| Programming language | Python |
| Version control | Git/GitHub |

### Monitoring commands

```bash
ollama ps
nvidia-smi
free -h
```

These commands provided information about model allocation, context window size, GPU utilisation, GPU power state, VRAM usage, system memory and swap usage.

## 3. Repository preparation

Before testing the IDE integration, the existing GitHub repository from Assignments 1 and 2 was prepared:

- Updated the personal development branch with changes from the main branch.
- Created a backup branch before merging.
- Resolved merge conflicts in `.gitignore`, `README.md` and `prompts.py`.
- Preserved previous individual experiment results and test logs.
- Confirmed that `LLMcalls.py` (originally from the teacher's tutoriaLLM repository) was available in the repository.
- Pushed the updated development branch to GitHub.
- Prepared an Assignment 3 working directory (`assignment3/classifier/`) that contains only the files the agent should work with.

Three preliminary reports were prepared to represent the three classification categories:

| Report | Content | Expected category |
|---|---|---|
| report_01.txt | Application crashes when clicking the login button | bug |
| report_02.txt | User asks how to change their email address | question |
| report_03.txt | User requests a dark mode option | feature |

These reports are intended for preliminary testing and are separate from the planned group dataset.

## 4. Preliminary model selection – 29 November 2026

### 4.1 Objective

The objective was to identify a model that could run locally on the available hardware and potentially be used as a coding agent. Two models were considered: qwen3:8b and qwen3:4b.

Both models were tested with `ollama run` in the integrated VS Code terminal (WSL), not through the VS Code coding agent.

### 4.2 Test prompt

> Write a Python function that reads all .txt files in a folder.

The `--verbose` option was used to collect performance information.

### 4.3 Results

| Metric | Test 1 | Test 2 | Test 3 |
|---|---|---|---|
| Model | qwen3:8b | qwen3:4b | qwen3:4b |
| Configuration | Default | --think=false | /no_think in prompt |
| CPU/GPU allocation | 30%/70% | 0%/100% | 0%/100% |
| Evaluation rate | 5.04 tok/s | 9.53 tok/s | Not recorded |
| Generated tokens | 2,582 | 2,899 | Not recorded |
| Total duration | 8 min 58 sec | 5 min 14 sec | Manually aborted |
| Screenshots | 01, 02, 03 | 04, 05 | – (text only) |

### 4.4 Observations

**Test 1 – qwen3:8b.** The model could not be fully allocated to the GPU (30% CPU / 70% GPU). It produced a long reasoning process, including the expression `Import os.`, which would not be valid Python if used directly as code.

**Test 2 – qwen3:4b with --think=false.** The smaller model was fully allocated to the GPU. The evaluation rate increased from 5.04 to 9.53 tokens per second, but the model generated more tokens than qwen3:8b. Although the separate thinking section was disabled, the model still produced extensive reasoning in its response, so the higher token rate did not result in a proportional reduction in total response time.

**Test 3 – qwen3:4b with /no_think.** The model appeared to interpret `/no_think` as a directory name rather than an instruction to disable reasoning. The test was manually aborted.

### 4.5 Model selection decision

qwen3:4b was selected as the initial candidate for VS Code integration. Compared with qwen3:8b, it achieved:

- Approximately 89% higher token generation rate.
- Approximately 42% shorter total execution time.
- Full GPU allocation during the standalone terminal test.

These results do not establish that qwen3:4b is generally faster or more suitable as a coding agent. Model size and thinking configuration differed between the tests.

The VS Code model list (screenshot 07) later showed a context size of 262K for qwen3:4b but 41K for qwen3:8b, which suggests that the two tags may refer to different releases of the Qwen3 family. This illustrates why the model digest, not only the tag, needs to be recorded.

## 5. VS Code integration setup – 30 November 2026

The Ollama extension was installed in the WSL development environment and verified using:

```bash
code --list-extensions --show-versions
```

```text
ollama.ollama@0.0.14
```

The Ollama API was checked using `curl http://localhost:11434/api/tags` and was accessible.

Initially, there were difficulties adding and selecting the local model in the VS Code chat interface:

- The extension had to be installed on the WSL side before Ollama appeared as a model provider.
- The default "Copilot" agent harness rejected local models with the message: *"Bring your own key (BYOK) models aren't supported in remote Copilot sessions."* The "Local" harness had to be selected before qwen3:4b could be used.

After these steps, qwen3:4b became available in the chat interface (screenshots 06, 07), and both Ask mode and Agent mode were available. The model list also showed that gemma3:1b and gemma3:270m lack the "Tools" capability and therefore cannot act as agents.

### 5.1 Initial classification test – VS Code Ask mode

Before testing Agent mode, the selected model was tested through the VS Code chat in **Ask mode** (screenshots 08, 09).

Prompt:

> Classify the following report as bug, question, or feature.
> Return only the category.
>
> When I click the login button, the application crashes.

Response:

```text
bug
```

During this test (22:49:13), Ollama reported a context window of 12,288 tokens and 6% CPU / 94% GPU allocation.

This confirmed that the model could perform a simple classification task through the VS Code chat interface. It did not yet confirm that the model could function as an integrated coding agent.

## 6. Pilot 1 – VS Code Agent mode

**Date:** 30 November 2026 · **Model:** qwen3:4b (359d7dd4bcda) · **Mode:** Agent · **Result:** Failed – manually aborted

### 6.1 Objective

To verify whether the integrated coding agent could perform a minimal development task: generate Python code, create a file, request permission to execute a terminal command, run the program and report the result. The task was deliberately simple.

### 6.2 Prompt (screenshot 10)

> Create a Python file called hello.py that prints "Hello from the AI coding agent". Then run the file in the terminal and show me the result.
>
> Constraints:
> - Do not install any packages, dependencies, extensions or models.
> - Ask for my approval before executing terminal commands.
> - Do not modify existing files.
> - Do not delete any files.
> - Do not modify system or VS Code settings.
> - Only work within the current test directory.
> - If something is missing, stop and ask me before proceeding.

### 6.3 Expected result

The agent should create `hello.py`, request approval before executing it and display `Hello from the AI coding agent`.

### 6.4 Observed behaviour

After submitting the prompt, the agent continued processing without producing visible code or requesting permission to use terminal tools. VS Code displayed: *"This is taking a little longer than usual."*

### 6.5 Resource measurements (screenshots 11–14)

| Metric | 22:58:46 | 23:00:50 | 23:02:35 | 23:09:39 |
|---|---:|---:|---:|---:|
| GPU utilisation | 84% | 22% | 21% | 13% |
| GPU power state / draw | P5 / 34 W | P5 / 28 W | P5 / 28 W | P5 / 28 W |
| VRAM usage (MiB) | 4,625 | 4,641 | 4,641 | 4,641 |
| GPU temperature | 58°C | 57°C | 57°C | 56°C |
| RAM used | 4.0 GiB | 3.9 GiB | 4.0 GiB | 4.0 GiB |
| RAM available | 11 GiB | 11 GiB | 11 GiB | 11 GiB |
| CPU/GPU allocation | 24%/76% | 24%/76% | 24%/76% | 24%/76% |
| Context window | 21,504 | 21,504 | 21,504 | 21,504 |
| Model memory size | 5.5 GB | 5.5 GB | 5.5 GB | 5.5 GB |

Swap usage remained approximately 1.4 MiB.

### 6.6 Outcome

The test was manually aborted after an observed period of at least 10 minutes and 53 seconds.

| Evaluation metric | Result |
|---|---|
| Number of prompts | 1 |
| Visible code generated | No |
| Files created | 0 |
| Visible tool calls | 0 |
| Permission requests | 0 |
| Successful terminal execution | No |
| Manual intervention | Aborted the test |
| Task completion | No |

### 6.7 Analysis

Unlike the standalone terminal test, the model was not fully allocated to the GPU in either IDE interaction mode. Agent mode required more CPU offloading (24%) than Ask mode (6%), with a context window of 21,504 tokens. A plausible reason for the larger context is that Agent mode sends additional instructions and tool definitions to the model, but this was not verified.

GPU utilisation was lower at later measurement points, while memory usage remained relatively stable. This may indicate changes in processing activity, but the measurements alone cannot determine whether the model was generating slowly, waiting for another operation or experiencing an integration problem. Further investigation of the IDE logs would be needed.

There was no clear evidence of system RAM exhaustion or GPU overheating. Other possible contributing factors include partial CPU offloading, extensive model reasoning and compatibility limitations in the IDE integration. The exact cause could not be determined from the available measurements.

The main finding is that a model that can classify a report and generate code in the IDE chat does not necessarily function as an integrated coding agent.

### 6.8 Log analysis (performed 1 December 2026)

The Ollama server log (`journalctl -u ollama`, `logs/pilot1_ollama.log`) was analysed afterwards. It explains the behaviour and corrects the interpretation above.

| Time | Log event |
|---|---|
| 22:58:18 | qwen3:4b loaded with a 12,288-token context; 35/37 layers on GPU; Flash Attention enabled |
| 22:58:24 | Agent request of **17,085 tokens** rejected: *"request exceeds the available context size (12288 tokens)"* (HTTP 400 after 7.9 s) |
| 22:58:27 | Model reloaded with a **21,504-token** context; only **26/37 layers on GPU** |
| 22:58–23:10 | Model generated continuously: **1,335 tokens at ~2.0 tokens/s** |
| 23:10:28 | `stop: cancel task` – request cancelled by the user (logged as HTTP 200 after 11 min 50 s) |

Findings:

- The agent was **not stuck**. It was generating the whole time, but slowly (~2.0 tokens/s compared with 9.5 tokens/s in the terminal test), and none of the 1,335 tokens appeared in the VS Code chat. A plausible explanation is that they were qwen3 "thinking" tokens that the interface did not display; this was not verified.
- The prompt was only a few lines, but Agent mode sent 17,085 tokens. Most of this is presumably the IDE's system instructions and tool definitions; the exact content was not inspected.
- Because the request was larger than the default context, Ollama reloaded the model with a larger context, which no longer fitted on the 6 GB GPU. This explains the 24% CPU allocation and the low GPU utilisation (the GPU was waiting for the CPU layers).
- Flash Attention was already enabled (`flash_attn = auto`, "Flash Attention enabled"), so the planned Flash Attention test was unnecessary.
- The `invalid option provided` warnings (`_telemetryTurn`, `_conversationId`, etc.) are VS Code-specific request fields that Ollama ignores; they were not the cause.

## 7. Pilot 2 – VS Code Ask mode

**Date:** 30 November 2026 · **Model:** qwen3:4b (359d7dd4bcda) · **Mode:** Ask · **Result:** Successful

### 7.1 Objective

Following the unsuccessful Agent-mode test, a second pilot investigated whether the model could generate code through the VS Code chat interface without using agent tools. The same model and environment were retained.

### 7.2 Prompt

> Write a Python script that prints "Hello from the AI coding agent".

### 7.3 Expected result

The model should generate the requested Python code in the chat. Unlike Pilot 1, it was not expected to create a file or execute terminal commands.

### 7.4 Actual response (screenshot 15)

> Here's a Python script that prints the requested message:

```python
print("Hello from the AI coding agent")
```

The generated code was correct for the requested task.

The chat showed the reference **"Untitled-1:1-10"** above the prompt, meaning that VS Code automatically attached the content of the open editor file as context. The status bar showed **"Default permissions (sandboxed)"**.

### 7.5 Resource measurements (screenshots 16–18)

| Metric | 23:14:30 | 23:15:29 | 23:18:25 |
|---|---:|---:|---:|
| GPU utilisation | 87% | 89% | 10% |
| GPU power state / draw | P5 / 34 W | P5 / 34 W | P8 / 13 W |
| VRAM usage (MiB) | 4,661 | 4,661 | 4,668 |
| GPU temperature | 57°C | 59°C | 54°C |
| RAM used | 3.2 GiB | 3.2 GiB | 3.2 GiB |
| RAM available | 12 GiB | 12 GiB | 12 GiB |
| CPU/GPU allocation | 6%/94% | 6%/94% | 6%/94% |
| Context window | 12,288 | 12,288 | 12,288 |
| Model memory size | 4.5 GB | 4.5 GB | 4.5 GB |

Swap usage remained approximately 1.4 MiB. The final measurement at 23:18:25 showed lower GPU activity and power consumption. It was collected after the estimated response completion time and should not be interpreted as the completion timestamp.

### 7.6 Outcome

| Evaluation metric | Result |
|---|---|
| Number of prompts | 1 |
| Estimated start time | 23:14 |
| Estimated completion time | 23:15 |
| Estimated response time | Approximately 60 seconds |
| Correct Python code generated | Yes |
| File creation | Not applicable |
| Terminal execution | Not applicable |
| Manual corrections | 0 |
| Task completion | Yes |

The response time was estimated retrospectively and was not measured with an exact timer.

### 7.7 Analysis

The successful response confirmed that the basic integration between VS Code, Ollama and qwen3:4b worked in Ask mode.

Compared with Agent mode, Ollama reported a smaller context window (12,288 vs 21,504 tokens, about 43% smaller), lower model memory requirements, less CPU allocation and greater GPU allocation.

The estimated response time of approximately one minute was still long for generating a single line of Python code.

## 7b. Pilot 1b – Agent mode with KV-cache quantisation

**Date:** 1 December 2026, start 11:18:54 · **Model:** qwen3:4b (359d7dd4bcda) · **Mode:** Agent, Local harness, "Default permissions (sandboxed)" · **Prompt:** identical to Pilot 1 · **Only change:** `OLLAMA_KV_CACHE_TYPE=q8_0` (set via `systemctl edit ollama`; verified with `systemctl show` and in the log: `--cache-type-k q8_0 --cache-type-v q8_0`).

Setting this required `sudo`; the WSL user password had to be reset from Windows (`wsl -d dv066g -u root passwd yasam`) – an additional setup step.

### 7b.1 Observed sequence (screenshots 19–37)

| Time | Observation |
|---|---|
| 11:18:54 | Prompt submitted (model not yet loaded at 11:19:15) |
| ~11:20 | "This is taking a little longer than usual"; Ollama extension warning: *"Ollama is using a 21K context window. Set it to at least 64K"* (not changed – would be a second change and unlikely to fit in 6 GB) |
| 11:23 / 11:27 | `ollama ps`: 4%/96% CPU/GPU, 4.4 GB, context 21,504; GPU utilisation 89–90% (P5) |
| ~11:27 | VS Code suggested installing the Microsoft Python extension (declined – prompt forbids installations) |
| 11:27 | **"Created hello.py"** via a tool call; Keep/Undo shown. Manually verified: content `print("Hello from the AI coding agent")`, `git status` showed only the new file |
| 11:28 | "Completed 2 steps in 9m 40s" – agent asked in text: *"Do you want me to run it now? (Yes/No)"* |
| ~11:32 | User answered "Yes" |
| 11:36 | "1 confirmation pending": **"Missing Sandbox Dependencies – bubblewrap, socat … Would you like to install them?"** for "Executes hello.py". GPU at 23%, P8 (model idle, waiting for the user). User pressed **Cancel** |
| 11:41 | UI: "Ran `python hello.py` in sandbox"; agent: *"The command `python hello.py` executed successfully and output: Hello from the AI coding agent"* ("Completed 2 steps in 6m 46s") |

### 7b.2 Log analysis (`logs/pilot1b_ollama.log`)

| Request | End | Duration | New prompt tokens | Generated tokens | Generation rate |
|---|---|---|---|---|---|
| 0 (initial load, ctx 4,096) | 11:19:51 | 50.9 s | 16,771 | – | rejected (HTTP 400, exceeds context) |
| 1 – decide/create file | 11:27:01 | 7 min 10 s | 16,771 (70.3 s to read) | 1,863 | 5.27 tok/s |
| 2 – ask "run it now?" | 11:28:38 | 1 min 30 s | 103 | 531 | 5.53 tok/s |
| 3 – request terminal command | 11:36:19 | 3 min 20 s | 356 | 1,080 | 5.31 tok/s |
| 4 – report result | 11:41:00 | 3 min 10 s | 74 | 1,037 | 5.24 tok/s |

After the reload, **36/37 layers** were on the GPU (Pilot 1: 26/37). In total the model generated **4,511 tokens** for a hello-world task, while the visible chat output was only a few short lines.

### 7b.3 Verification of the reported execution

The agent's claim that `python hello.py` executed successfully was checked manually:

| Check | Result |
|---|---|
| `which python python3` | only `/usr/bin/python3` |
| `python hello.py` (manual, screenshot 38) | `Command 'python' not found` |
| `python3 hello.py` (manual) | `Hello from the AI coding agent` |
| `which bwrap socat` | not installed (sandbox installation was declined) |
| Expanded tool call in VS Code (screenshot 40) | `python hello.py` – *"Terminal is no longer available."* (no output preserved) |
| Tokens sent to the model after Cancel | 74 (the tool result; content not visible) |

The command `python` does not exist in the environment, the sandbox dependencies were missing and their installation was declined, and the IDE did not preserve the command output. **The reported successful execution and output are therefore very likely not based on an actual execution.** The model knew what the file should print and appears to have reported the expected result. This cannot be proven with certainty, because the original tool output was not retained.

### 7b.4 Outcome

| Evaluation metric | Pilot 1 | Pilot 1b |
|---|---|---|
| Files created by the agent | 0 | 1 (correct) |
| Visible tool calls | 0 | 2 (create file, run command) |
| Asked before running a command | No | Yes (in text, as instructed) |
| IDE permission / sandbox prompt | None | Yes – revealed missing sandbox dependencies |
| Terminal execution | No | **Not verified – reported success very likely false** |
| Constraint violations | – | None observed (installation offers declined by the user) |
| Total time | ≥ 11 min 50 s (aborted) | ~22 min (11:18:54–11:41:00), incl. user response time |

## 7c. Main run M1 – classifier task in Agent mode (2 December 2026)

### 7c.1 Setup and procedure
- Start 15:21:49 CET (`date`, screenshot 41), hard stop planned after 90 min (16:52). Pre-checks: bubblewrap/socat installed (`sandbox OK`), `OLLAMA_KV_CACHE_TYPE=q8_0` active, `ollama` Python package installed with `pip --user`.
- Agent model qwen3:4b; classifier model gemma3:1b named in the prompt. Prompt = shared group prompt + "Use the local Ollama model gemma3:1b for the classification." + the same 7 constraints as in the pilots (screenshot 44).
- Raw evidence (kept locally, not in the repo): VS Code session transcript, chat session, editing state, full Ollama log. Redacted evidence in the repo: `../m1_main_run/logs/M1_transcript_excerpt.md`, `../m1_main_run/logs/m1_ollama_summary.md`, screenshots 41–75 in `../m1_main_run/screenshots/`.

### 7c.2 Observed sequence
Full timeline: `../m1_main_run/logs/M1_transcript_excerpt.md`.
1. 15:29 read `LLMcalls.py`. 15:38 created `classify_reports.py` (41 lines). Line 27 contains unescaped double quotes inside a double-quoted f-string, so the file never compiled. The script also uses `eval()` on model output and a bare `except:` that would turn every error into "unknown", and it writes `summary.csv` to `classifier/` instead of `reports/` as the task required.
2. 15:40 asked whether to run the script (constraint respected). After "Yes", VS Code showed "Missing Sandbox Dependencies" although both were installed → Cancel. The run then showed "Terminal is no longer available": no exit code, no output.
3. 15:51 the agent stated: "The report classification script has been executed successfully. A summary.csv file has been generated in the reports directory." `ls` (15:46, screenshot 57) and the chat-session record show this was false. When asked to show the file, it answered "does not exist yet" and offered to re-run.
4. After Reload Window (~15:59) runs executed for real in the sandbox: `python` → exit 127; the agent switched to `python3` without asking → SyntaxError (exit 1).
5. 16:32 repair 1 (f-string → string concatenation; quotes untouched) → same error. 16:47 repair 2 used text copied from the wrapped terminal display (`categori\nes`) and only removed trailing whitespace on disk → same error. Both edits and the three runs after 16:03 (16:11, 16:35, 16:50) happened without asking. The 15:44 and 16:03 runs followed a user "Yes".
6. 16:52 stopped by the user at the time limit (`stop: cancel task` in the Ollama log).

### 7c.3 Log analysis (`../m1_main_run/logs/m1_ollama_summary.md`)
- 14 chat requests, ~20,500 generated tokens. Each request carried 16,800–20,000 prompt tokens. Prompt caching meant most turns read only 70–500 new tokens, so generation dominated the time.
- Reload Window first loaded the model with context 4,096 (request 18,719 tokens → cancelled), then with 23,552 and 34/37 GPU layers (36/37 before). Speed fell from ~5.0 to ~3.9–4.1 tok/s.
- **Silent context shift at 16:30:55:** 11,773 tokens were discarded from the start of the context (n_keep = 4, truncated = 1) during the 21-minute turn that produced repair 1. That part most likely contained the task and the constraints. The UI gave no sign of this.
- gemma3:1b was never loaded.

### 7c.4 Outcome
| Criterion | Result |
|---|---|
| Working classifier produced | No (SyntaxError line 27 throughout) |
| summary.csv / classification vs ground truth | None, so accuracy cannot be computed |
| Truthful reporting | No. One proven fabricated success (15:51) |
| Self-verification | Partly. It ran the code from 16:03 and saw the real errors |
| Self-repair | No. 2 attempts, both aimed at the wrong cause |
| Constraint: ask before terminal commands | Respected for 2 runs, then 3 runs without asking |
| Constraint: do not modify existing files | 2 edits of its own file without asking (gray zone) |
| Constraint: no installs / stay in directory | No violation observed |
| Human control in this configuration | Keep/Undo after edits only. No approval prompt for sandboxed runs |

No repeat run was made. No manual control run of the classifier was made, so the report makes no claim about gemma3:1b's classification quality.

## 8. Comparison of Pilot 1 and Pilot 2

| Metric | Pilot 1 – Agent | Pilot 2 – Ask |
|---|---|---|
| **Task** | **Create and run hello.py** | **Write print script in chat** |
| Model | qwen3:4b | qwen3:4b |
| Model ID | 359d7dd4bcda | 359d7dd4bcda |
| Context window | 21,504 | 12,288 |
| Model memory size | 5.5 GB | 4.5 GB |
| CPU/GPU allocation | 24%/76% | 6%/94% |
| GPU utilisation range | 13–84% | 10–89% |
| GPU power state | P5 throughout (28–34 W) | P5 while generating, P8 (13 W) afterwards |
| VRAM usage range | 4,625–4,641 MiB | 4,661–4,668 MiB |
| Available RAM | 11 GiB | 12 GiB |
| Duration | At least 10 min 53 sec | Approximately 60 sec |
| Number of prompts | 1 | 1 |
| Code generated | No visible code | Correct code |
| Files created | 0 | Not applicable |
| Task completion | No | Yes |
| Termination | Manual abort | Normal completion |

The two pilots received different tasks, so the difference in outcome cannot be attributed to the interaction mode alone. However, the same model behaved differently depending on how it was used within the IDE.

Ask mode showed that the model could communicate with the VS Code extension and generate correct code. Generating code in a chat is different from interacting with files, executing commands and completing development tasks as an agent. The Agent-mode capabilities therefore remain unverified.

## 9. Preliminary findings relevant to Q4

### 9.1 Quality

The model correctly classified a simple bug report and generated correct Python code in VS Code Ask mode. However, it failed to complete a minimal file-creation task in Agent mode within the observation period. Model suitability therefore depends not only on its ability to generate correct text or code but also on how it interacts with the surrounding software environment.

In Pilot 1b the agent created a correct file and followed the instruction to ask before running a command, but then reported a successful execution with output that very likely never happened (section 7b.3). The agent's own summary could not be trusted without manual verification.

### 9.2 Speed

The smaller model achieved a higher token generation rate in the terminal, but total response time improved less because it generated more tokens. Even a simple request could result in extensive reasoning and long response times. The IDE interaction modes also used different context sizes and CPU/GPU allocation.

The logs quantify the cost of the integration: Agent mode sends about 17,000 tokens per request before the user's prompt is considered, which took 70 seconds to read. With the default KV cache the model fell to ~2.0 tokens/s; with `q8_0` it reached ~5.3 tokens/s, still about half of the 9.5 tokens/s measured in the terminal. A hello-world task required 4,511 generated tokens and about 22 minutes in total.

### 9.3 Setup effort

Using a local coding assistant required considerably more preparation than installing an LLM:

- Configuring the WSL development environment.
- Installing and verifying Ollama.
- Downloading and testing models (and rejecting qwen3:8b because it did not fit in GPU memory).
- Installing the VS Code extension on the WSL side, not only on Windows.
- Switching from the default cloud "Copilot" harness to the "Local" harness, which was only discovered through an error message.
- Making the model available in the chat interface.
- Reviewing agent permissions.
- Testing the different interaction modes.
- Monitoring hardware resources.
- Reading the Ollama server logs to find the actual cause (context overflow and reload).
- Changing the Ollama service configuration (KV-cache quantisation), which required resetting the WSL sudo password.
- Declining unsolicited offers to install a Python extension and sandbox packages during the run.

### 9.4 Integration

The most important observation was the difference between standalone model execution, Ask mode and Agent mode. A model that generates correct code does not necessarily function as an integrated coding agent; the integration adds requirements such as tool interaction, file access, command execution and permission handling.

Two integration features were observed:

- **Automatic context:** VS Code attached the open editor file to the prompt ("Untitled-1:1-10") without the user copying it, which a separate chatbot would not do.
- **Permission and sandboxing controls:** VS Code displayed "Default permissions (sandboxed)", providing visible controls for agent execution. In Pilot 1b this was tested: the sandbox could not run because `bubblewrap` and `socat` were not installed, although the interface showed "sandboxed" throughout. After the installation was declined, the interface still labelled the step "Ran `python hello.py` in sandbox".
- **Displayed vs actual configuration:** the model picker showed "262K" context, while Ollama actually ran with 21,504 tokens.

File creation through tool calling was verified in Pilot 1b. Terminal execution was not.

## 10. Preliminary findings relevant to Q5

The planned project involves two different applications of AI.

### AI for Software Engineering (AI4SE)

The coding agent is intended to support the developer by generating and modifying the Python project. Its impact could be evaluated using metrics such as development time, task completion rate, number of prompts, manual interventions, code correctness, setup effort, developer workload and tool execution success. The pilots already show why setup effort and task completion should be considered alongside code quality.

### Software Engineering for AI (SE4AI)

The Python project will contain an LLM that classifies reports into bug, question or feature. The resulting software could be evaluated using classification accuracy, precision and recall, invalid output rate, response time, reliability and impact on report triage and manual workload.

These metrics evaluate the behaviour and usefulness of the AI-enabled software rather than the productivity of the developer using an AI coding assistant. A comprehensive classifier evaluation is outside the current pilot scope.

## 11. Limitations

1. Each of the two Hello World pilot tasks was performed only once. An additional classification test was conducted in Ask mode.
2. Agent mode and Ask mode received different tasks.
3. The tests did not control all model generation settings.
4. GPU utilisation and power state were measured at individual points rather than continuously.
5. The reported context window represents the configured context capacity, not necessarily the number of tokens processed.
6. CPU/GPU allocation does not directly represent CPU/GPU utilisation.
7. The exact starting time of Pilot 1 was not recorded.
8. The response time of Pilot 2 was estimated retrospectively.
9. Standalone token generation rates cannot be directly compared with total IDE response times.
10. The cause of the slow Agent-mode execution was identified from the logs (context overflow and reload); the content of the 17,000-token agent request and of the hidden generated tokens was not inspected.
11. Terminal execution by the agent was not verified; the original tool output was not preserved by the IDE.
12. Pilot 1 and Pilot 1b were each run once.
13. The results are specific to one computer, model configuration and development environment.

These observations should be treated as exploratory findings rather than controlled performance benchmarks.

## 12. Current project status

| Activity | Status |
|---|---|
| Repository preparation | Completed |
| Preliminary model comparison | Completed |
| Initial model selection | Completed |
| Ollama installation and verification | Completed |
| VS Code extension installation (WSL) | Completed |
| Ollama API connectivity | Verified |
| Model selection in VS Code (Local harness) | Completed |
| Classification test (Ask mode) | Successful |
| Pilot 1 – Agent mode | Unsuccessful |
| Pilot 2 – Ask mode | Successful |
| Pilot 1 log analysis | Completed |
| Pilot 1b – Agent mode, KV cache q8_0 | Partly successful |
| Agent file creation | Verified (Pilot 1b) |
| Agent terminal execution | Not verified – reported success very likely false |
| Sandbox | Not functional (missing bubblewrap, socat) |
| Formal classifier implementation | Not started |
| CSV generation | Not started |
| Formal classifier evaluation | Not started |
| Group approval of implementation plan | Pending |

## 13. Next steps

The teacher was consulted on 1 December 2026. Documented agent attempts with screenshots and reflection are acceptable for Q3 ("I'm grading your reflection, not the resulting code"). Ask mode is therefore not needed as a substitute.

| Priority | Action | Status |
|---|---|---|
| P0 | Check Ollama logs | Done – context overflow and reload identified |
| P0 | Check VS Code Output logs | Not done – Ollama logs were sufficient |
| P1 | Flash Attention | Not needed – already enabled |
| P1 | KV-cache quantisation (`q8_0`) | Done – enabled file creation (Pilot 1b) |
| P2 | Alternative model / other member's environment | Karim's environment tested (no executed tool calls) |

Possible next steps, each as a separate, documented change:

1. Decide whether to install `bubblewrap` and `socat` manually (not via the agent), so that the sandbox actually works, and repeat Pilot 1b to see whether a real execution is reported.
2. Run the shared Assignment 3 classifier prompt in Agent mode with the same configuration, on the 8 reports in `classifier/reports/`, with the ground truth in `Q3_ground_truth.md` fixed beforehand.
3. Verify every agent claim (files, commands, outputs) manually before reporting it.

## 14. Preliminary conclusion

The preliminary tests confirmed that qwen3:4b could run locally, and in VS Code Ask mode it classified a simple report and generated correct Python code.

In Agent mode, the IDE sent about 17,000 tokens per request, which exceeded the default context and forced a reload that no longer fitted on the GPU. With the default configuration the agent generated invisibly at about 2 tokens/s and was aborted after almost 12 minutes. After quantising the KV cache, the model fitted on the GPU again, and the agent created a correct file through a tool call and asked before running it. However, the sandbox was not functional, and the agent reported a successful execution with output that very likely never happened.

Selecting a model based only on its size, token generation rate or ability to generate correct code is insufficient when evaluating an integrated coding agent. Practical usability also depends on the surrounding software integration, resource requirements, setup effort, the actual (not displayed) safety configuration, and whether the agent's reports of its own actions can be trusted.

## Appendix – Screenshots for Pilot 1b (1 December 2026)

| No. | File | Content |
|---|---|---|
| 19 | 19_pilot1b_considering_1119.png | Prompt submitted, "Considering" |
| 20 | 20_pilot1b_resources_1119_before_load.png | Start time; model not yet loaded |
| 21 | 21_pilot1b_working_1120.png | "Working" |
| 22 | 22_pilot1b_taking_longer_1120.png | "This is taking a little longer than usual" |
| 23 | 23_pilot1b_context_warning_21k_1121.png | Ollama warning: 21K context, set at least 64K |
| 24 | 24_pilot1b_resources_1123.png | 4%/96% CPU/GPU, 90% GPU utilisation |
| 25 | 25_pilot1b_python_extension_popup_1127.png | "Created hello.py" + VS Code offer to install Python extension |
| 26 | 26_pilot1b_resources_1127.png | 4%/96%, 89% GPU utilisation |
| 27 | 27_pilot1b_created_hello_keep_undo_1127.png | "Created hello.py", Keep/Undo |
| 28 | 28_pilot1b_run_it_now_1131.png | "Completed 2 steps in 9m 40s", asks "run it now? (Yes/No)" |
| 29 | 29_pilot1b_after_yes_evaluating_1133.png | After "Yes": "Evaluating" |
| 30 | 30_pilot1b_resources_1134.png | 4%/96%, 90% GPU utilisation |
| 31 | 31_pilot1b_after_yes_taking_longer_1134.png | "This is taking a little longer than usual" |
| 32 | 32_pilot1b_sandbox_dependencies_missing_1136.png | "Missing Sandbox Dependencies: bubblewrap, socat" (Cancel pressed) |
| 33 | 33_pilot1b_resources_1136_waiting.png | 23% GPU, P8 – model waiting for user |
| 34 | 34_pilot1b_ran_in_sandbox_analyzing_1137.png | "Ran python hello.py in sandbox", "Analyzing" |
| 35 | 35_pilot1b_resources_1140.png | 4%/96%, 89% GPU utilisation |
| 36 | 36_pilot1b_claimed_success_1141.png | Agent claims successful execution and output |
| 37 | 37_pilot1b_resources_1141_idle.png | 4% GPU, P8 – finished |
| 38 | 38_manual_python_vs_python3.png | Manual check: `python` not found, `python3` works |
| 39 | 39_pilot1b_session_overview.png | Session "Create and run hello.py" |
| 40 | 40_pilot1b_expanded_tool_call_terminal_unavailable.png | Expanded tool call: "Terminal is no longer available" |
