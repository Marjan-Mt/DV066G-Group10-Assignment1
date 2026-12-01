# Q3 – Log: AI coding agent in VS Code (raw material for Q3, Q4, Q5)

Fill in AS YOU GO. Don't reconstruct afterwards.

## Setup
| Item | Value |
|---|---|
| Machine (CPU/RAM/GPU, OS) | HP ZBook Fury, 32 GB RAM (WSL: 15 GiB), RTX A3000 Laptop 6 GB, WSL2 Ubuntu |
| VS Code version | |
| Ollama extension version | |
| Ollama version (`ollama --version`) | 0.40.14 |
| Agent model (coding assistant) + digest | qwen3:4b, 359d7dd4bcda (qwen3:8b 500a1f067a9f tested and rejected) |
| Classifier model (called by the generated code) + digest | gemma3:1b, 97558784bdc9 (planned) |
| Setup time (start → first working chat) | |
| Setup problems | |

## Terminal model tests before using the agent (29 Nov, `ollama run` in VS Code integrated terminal, WSL)
Prompt: "Write a Python function that reads all .txt files in a folder." (`--verbose`)

| Test | Model / setting | CPU/GPU (`ollama ps`) | Eval rate | Output tokens | Total | Notes | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | qwen3:8b default | 30%/70% (6.0 GB) | 5.04 tok/s | 2582 | 8m58s | Long thinking; wrote `Import os.` in reasoning | 01_qwen3-8b_verbose_stats, 02_qwen3-8b_ollama_ps_nvidia_smi, 03_qwen3-8b_thinking_import_os |
| 2 | qwen3:4b `--think=false` | 100% GPU (3.2 GB) | 9.53 tok/s | 2899 | 5m14s | No "Thinking..." header, but long reasoning in the answer itself | 04_qwen3-4b_ollama_ps_nvidia_smi, 05_qwen3-4b_think_false_reasoning (stats as text) |
| 3 | qwen3:4b, "/no_think" in prompt | 100% GPU | – | – | stopped | Did not treat /no_think as an instruction; interpreted it as a folder path | (text only) |

Decision: qwen3:4b (fits in GPU). Default context 4096 tokens – may be too small for agent use.

## Test reports (written by us, not by the agent)
| File | Our label | Why / ambiguous? |
|---|---|---|
| report_01.txt | bug | |

## Agent interactions
| # | Time | Prompt to agent (verbatim) | What it did (files, tool calls) | Duration | Worked? | Our manual fix | Screenshot |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | screenshots/01_... |

## Result of running the generated classifier
| File | Our label | Model label (run 1) | Run 2 | Run 3 |
|---|---|---|---|---|

## Surprises (quality, speed, setup effort) → Q4

## AI4SE vs SE4AI observations → Q5
