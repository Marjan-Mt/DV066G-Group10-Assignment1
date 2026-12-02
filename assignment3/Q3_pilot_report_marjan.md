# Q3 Pilot Report — Marjan

## Setup

- Computer: MacBook Air with 8 GB unified memory
- Ollama version: 0.40.19
- IDE: Visual Studio Code
- Ollama extension: 0.0.14
- Branch: `marjan`
- Test reports: `marjan_01.txt` to `marjan_05.txt`

## Goal

The goal was to test whether a local open-source model in VS Code Agent mode could create a Python program that reads reports, classifies them as `bug`, `question`, or `feature`, and saves the results in a CSV file.

## Agent experiments

### qwen2.5:1.5b

The first request failed because the prompt contained 32,805 tokens, which exceeded the model's 32K context window. In another attempt, VS Code reported that the static system messages and tool definitions exceeded the model's context budget. Disabling several optional tools did not resolve the problem.

The Agent was therefore unable to create `main.py`.

### qwen3.5:4b

VS Code recommended qwen3.5:4b for stronger coding and tool use. The model was installed and selected, but the MLX runner failed with a Metal `Insufficient Memory` error.

Activity Monitor showed that the Mac had 8 GB of physical memory and had recently experienced memory pressure and swap usage.

### llama3.2:latest

The Agent remained in the processing state without creating `main.py`. During one attempt, the entire Mac became unresponsive. It was not possible to capture the final state because the computer no longer responded to normal input and had to be restarted.

### qwen3.5:0.8b

This smaller model reached the tool-calling stage, but the tool calls failed. One attempt reported `Edit File failed`. Another terminal call omitted the required command field. The requested file was not created.

## Direct Ollama test through Python

To separate model inference from Agent integration, qwen2.5:1.5b was tested directly through `LLMcalls.py`.

A simple request returned `OK` in 1.87 seconds. This confirmed that Python could communicate with the local Ollama model.

The model was then used twice to classify `marjan_01.txt`. The expected label was `bug`.

| Run | Model output | Time | Evaluation |
|---|---|---:|---|
| 1 | bug | 21.09 s | Correct |
| 2 | feature | 1.86 s | Incorrect |

The different outputs for the same report demonstrate non-deterministic behaviour. They also show that the model and Python integration could work even though the IDE Agent could not reliably use its tools.

## Reflection

The main difficulty was the integration between the local models and the IDE tools. A model could answer correctly through Python while failing to create or edit files in Agent mode.

Larger models did not automatically solve the problem. qwen3.5:4b exceeded the available memory, while qwen3.5:0.8b produced invalid tool calls. The experiments also showed that Agent actions must be checked through the file system and terminal output. A processing status or attempted tool call does not prove that the requested file was created.

No working classifier project was produced by Marjan's Agent experiments. The unsuccessful attempts are retained as results because the assignment assesses the reflection on the integration rather than the quality of the resulting code.

## Screenshots

- `screenshots/marjan/01_qwen35_4b_insufficient_memory.png`
- `screenshots/marjan/02_llama32_agent_slow_no_output.png`
- `screenshots/marjan/03_llmcalls_ok_agent_still_waiting.png`
- `screenshots/marjan/04_qwen35_08b_edit_file_failed.png`
- `screenshots/marjan/05_qwen25_report01_misclassified_as_feature.png`
