# Assignment 3 – Setup and Pilot Test Report

**Course:** DV066G – AI Engineering
**Group:** 10
**Performed by:** Yasaman
**Test dates:** 29–30 November 2026
**Status:** Preliminary testing completed – formal implementation pending

Screenshots referenced below are in `assignment3/screenshots/` (01–18).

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

### 9.2 Speed

The smaller model achieved a higher token generation rate in the terminal, but total response time improved less because it generated more tokens. Even a simple request could result in extensive reasoning and long response times. The IDE interaction modes also used different context sizes and CPU/GPU allocation.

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

### 9.4 Integration

The most important observation was the difference between standalone model execution, Ask mode and Agent mode. A model that generates correct code does not necessarily function as an integrated coding agent; the integration adds requirements such as tool interaction, file access, command execution and permission handling.

Two integration features were observed:

- **Automatic context:** VS Code attached the open editor file to the prompt ("Untitled-1:1-10") without the user copying it, which a separate chatbot would not do.
- **Permission and sandboxing controls:** VS Code displayed "Default permissions (sandboxed)", providing visible controls for agent execution. However, their actual enforcement was not tested because the agent did not reach the terminal execution stage.

Tool calling, file creation and terminal execution still need to be verified before the actual Assignment 3 implementation.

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
10. The exact cause of the unsuccessful Agent-mode execution remains unknown.
11. Successful tool calling, file creation and terminal execution have not yet been verified.
12. The results are specific to one computer, model configuration and development environment.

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
| Agent file creation | Not verified |
| Agent terminal execution | Not verified |
| Formal classifier implementation | Not started |
| CSV generation | Not started |
| Formal classifier evaluation | Not started |
| Group approval of implementation plan | Pending |

## 13. Next steps

The next priority is to establish a functioning coding agent rather than conduct further extensive performance experiments.

A short, time-boxed feasibility test will be conducted, changing one setting at a time:

| Priority | Action | Purpose |
|---|---|---|
| P0 | Check VS Code Output logs | Identify possible integration errors |
| P0 | Check Ollama logs | Identify model or API errors |
| P1 | Test Flash Attention, if available | Investigate memory and performance improvement |
| P1 | Test KV-cache quantisation, if available | Reduce the context's memory requirements |
| P2 | Alternative tool-capable local model | Fallback |
| P2 | Another group member's development environment | Fallback |

If Agent mode still does not work after the time-boxed feasibility test, an alternative tool-capable local model or another group member's development environment will be considered.

If no working agent environment can be established, the unsuccessful integration will be documented. The teacher will be consulted before using Ask mode as an alternative implementation approach, since it does not provide the same agent capabilities.

Once a working approach is chosen and the group has approved the plan:

1. Submit the agreed Assignment 3 prompt in the IDE.
2. Document the agent's actions and responses.
3. Capture screenshots throughout the implementation.
4. Record any errors, hallucinations and manual interventions.
5. Attempt to execute the generated classifier.
6. Inspect and save the generated CSV file.
7. Publish the implementation, screenshots and observations in the GitHub repository.
8. Use the collected evidence to answer Q3, Q4 and Q5.

## 14. Preliminary conclusion

The preliminary tests confirmed that qwen3:4b could run locally, and in VS Code Ask mode it classified a simple report and generated correct Python code.

However, the same model did not complete a minimal development task in Agent mode. The tests also revealed differences in context size, model allocation and response time between terminal execution and the IDE interaction modes.

Selecting a model based only on its size, token generation rate or ability to generate correct code is insufficient when evaluating an integrated coding agent. Practical usability also depends on the surrounding software integration, resource requirements, setup effort and the ability to complete development tasks using tools.
