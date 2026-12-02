# DV066G – Group 10

- [Assignment 1: Local LLMs with Ollama](#assignment-1-local-llms-with-ollama)
- [Assignment 2: Testing `ask_capital`](#assignment-2-testing-ask_capital)
- [Assignment 3: AI coding agent in VS Code](#assignment-3-ai-coding-agent-in-vs-code)

## Assignment 1: Local LLMs with Ollama

## Purpose

We ran the same prompts through small open models locally with Ollama and the ollama Python library, saved the answers to CSV and compared speed, correctness and hallucinations.

## Prompts:

1. What is the biggest planet in the solar system?
2. List the eight planets from largest to smallest by diameter.
3. What is Jupiter’s diameter in km?

## Models

### Karim

- llama3.2:1b
- gemma3:1b

The test were run on a MSI thin with 16 GB RAM

### Marjan

- `llama3.2:latest`
- `qwen2.5:1.5b`

The tests were run on a MacBook Air M1 with 8 GB RAM.

### Yasaman

- llama3.2:1b
- gemma3:1b

The tests were run on a HP ZBook Fury with 32 GB RAM.

## How to run

### Karim

These instructions are for windows, Install ollama from [https://docs.ollama.com/quickstart#local](https://docs.ollama.com/quickstart#local) .

In cmd get the models by typing in ollama pull model, ex ollama pull llama3.2:1b

```bash
py install ollama
```

and then call to the script using py prompts.py

### Marjan

These instructions are for macOS.

```bash
ollama pull llama3.2:latest
ollama pull qwen2.5:1.5b
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ollama
```

Keep `prompts.py` and `LLMcalls.py` together. In `prompts.py`, use the models above and set:

```python
results_csv = "marjan_planets_results.csv"
```

```bash
python prompts.py
```

### Yasaman

These instructions are for Windows with WSL2 (Ubuntu 24.04). Ollama 0.40.14.

```bash
sudo apt-get install -y zstd python3-venv
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2:1b
ollama pull gemma3:1b
python3 -m venv ~/.venvs/dv066g && source ~/.venvs/dv066g/bin/activate
pip install ollama
python prompts.py
```

Output: `results_yasaman.csv` (run 1) and `results_yasaman_run2.csv` (run 2, same prompts about 3 minutes later).

## Results and observations

### Marjan

#### Llama 3.2

Llama correctly answered that Jupiter is the biggest planet. However, it said Jupiter has about 1,475 times Earth's mass. The correct value is about 318 times Earth's mass.

It listed the planets in the correct order:

Jupiter, Saturn, Uranus, Neptune, Earth, Venus, Mars, Mercury.

For Jupiter's diameter, it gave 142,984 km. This is the equatorial diameter, although the answer did not explain which diameter it used.

#### Qwen 2.5

Qwen also correctly named Jupiter as the biggest planet. It gave a diameter of 139,822 km, which is the mean diameter. However, its extra statement about a sphere with a diameter of 39 km did not make sense as an explanation of Jupiter's size.

Its planet order was incorrect. It placed Venus after Mars and Mercury and called Venus the smallest planet. Venus should be between Earth and Mars. Mercury is the smallest.

For the final question, Qwen gave Jupiter's equatorial diameter of 142,984 km. The different diameter values are not necessarily a contradiction, but the model should explain whether it means the average or equatorial diameter.

### Yasaman

I ran the same three prompts twice with both models to see if the answers change between runs.

#### Llama 3.2 (1b)

Llama answered all three questions correctly in both runs and listed the planets in the correct order. The mistakes were in details nobody asked for. In run 1 it said Jupiter is "more than 1,300 times the size of Earth", which is right for volume. In run 2 the same sentence became "1,300 times the diameter of the Earth", which is wrong (about 11 times). It also converted Jupiter's diameter to 87,975 miles in one answer and 88,846 miles in the next (the correct value is 88,846).

#### Gemma 3 (1b)

Gemma also answered the main questions correctly and listed the planets in the correct order, but it hallucinated more in the extra details:

- Run 1: "Jupiter has a mass approximately 318 times that of all the other planets combined". 318 is Jupiter's mass compared to Earth, not to all other planets (about 2.5 times).
- Run 1: "roughly the size of several thousand Earths". About 1,300 Earths fit inside Jupiter.
- Run 2: "Jupiter holds roughly 95% of the total mass of the solar system". The Sun holds about 99.8%.
- Run 2: 142,984 km = "91,000 miles". The correct conversion is 88,846 miles.
- It made up today's date: "October 26, 2023" in run 1 and "November 2, 2023" in run 2. The model has no clock and guesses a date from its training data.

Both models mixed equatorial and mean diameters in the same list without saying so.

#### Non-determinism

Same prompt, same model, same machine, a few minutes apart, but the details changed. Some errors disappeared and new ones appeared. One run is not enough to judge a model.

### Karim

Both of my models gave correct answers, however gemma always added onto each of the measurement queries that these measurements are approximations and can be reported differently from different sources, whilst llama only did so for 1 out of 4 queries. For these queries I would say they were about the same as what I would expect from ChatGPT.

## Timing and limitations

### Karim

The longest time it took for any query was 3.7 s and the quickest was 0.16 s.

### Marjan

Llama took 7.32 seconds to answer the biggest-planet question, 7.20 seconds to list the planets by diameter, and 0.96 seconds to give Jupiter’s diameter.

Qwen took 3.58, 2.08 and 0.40 seconds for the same questions. Qwen was faster for all three questions in this run.

### Yasaman

Gemma's first request took 52 seconds, most likely because the model had to be loaded into memory (cold start). I ran it right after downloading the model. In run 2 the same question took under 7 seconds. The answer length was similar in both runs so the difference is not explained by length. Gemma also wrote much longer answers than Llama, which takes more time.

## Learning

**LLMs predict tokens, they do not look facts up.**

LLMs are pre-trained by hiding a word and predicting it and GPTs predict the next word. Text is split into numbers. This explains why the models got well-known facts right (Jupiter is the biggest planet) but attached real numbers to the wrong quantity: Llama said "1,475 × Earth's mass" (Marjan's run), and Gemma said "318 × all other planets" (Yasaman's run). It also explains why unit conversions to miles gave different results.

**Hallucinations sound right.**

"Hallucinations can sound right even when they are fundamentally wrong or unverifiable". None of the wrong answers sounded uncertain. We could only find the errors because our prompts had answers we could check against NASA's fact sheet.

**The same prompt gives different answers.**

The model samples each next token and temperature controls how random the choice is. Karim found no errors with llama3.2:1b and gemma3:1b, while Yasaman found several with the same models and prompts. Yasaman's two runs also differed from each other. "Test outputs over many runs": one run is not enough to judge a model.

**Small models can make factual mistakes.**

Qwen 2.5 (1.5B) got the planet order wrong (Marjan's run). Every model got the main question right but errors appeared in harder or extra details.

**We cannot tell where an answer comes from.**

The models do not look up sources when they answer. They generate text from patterns learned from their training data and we do not know exactly what that data contained. This may explain why the models mixed mean and equatorial diameters without saying which one they used. Gemma listed links to NASA and Space.com, it generated them as text and did not read them. As the course slides put it, "some AI models are difficult to understand, making their decisions hard to explain". To trust an answer, we had to check it against a source ourselves.

**Speed depends on more than the model.**

The first request includes loading the model into memory. Longer answers take longer and we used different hardware so times are not directly comparable between members.

**Why this matters for AI engineering.**

If an LLM is used as a software component its output must be tested over many runs and checked against a trusted source because it can be fluent, confident and wrong.

## Sources used to check the answers

NASA Planetary Fact Sheet

W45. Intro to the course and to AI, Beatriz Cabrero-Daniel | 26-11-02


## Assignment 2: Testing `ask_capital`

## Purpose

We tested `ask_capital` with Python's `unittest`: a consistency test that asks the same question several times, and LLM-as-a-judge tests where one model checks another model's answer. We used gemma3:1b and llama3.2:1b, both as responder and as judge. In an extra experiment we also used qwen2.5:1.5b as responder and llama3.2:latest as judge.

The code is in `Group10_judge.py` and `LLMcalls.py`. Our full test logs and prompt experiments are in [assignment2_test_logs.md](assignment2_test_logs.md).

## How to run

1. Install Ollama (<https://docs.ollama.com/quickstart>) and pull the models:
   ```bash
   ollama pull gemma3:1b
   ollama pull llama3.2:1b
   ```
2. Install the Python library in a virtual environment:

   | System | Commands |
   |---|---|
   | Windows (cmd) | `py -m venv .venv` → `.venv\Scripts\activate` → `py -m pip install ollama` |
   | macOS / Linux / WSL | `python3 -m venv .venv` → `source .venv/bin/activate` → `pip install ollama` |

3. Keep `Group10_judge.py` and `LLMcalls.py` in the same folder and run:
   ```bash
   python3 Group10_judge.py -v      # Windows: py Group10_judge.py -v
   ```

## Results from repeated runs (first three tests in `Group10_judge.py`)

Responder gemma3:1b, judge llama3.2:1b. We ran these three tests 6 times.

| Run | `test_is_right` (country, correct out of 3) | `test_judge_accepts_right_capital` | `test_judge_rejects_invented_capital` |
|---|---|---|---|
| 1 | ok (Sweden, 3/3) | FAIL | ok |
| 2 | ok (United Kingdom, 3/3) | FAIL | ok |
| 3 | ok (United Kingdom, 3/3) | FAIL | ok |
| 4 | ok (Sweden, 3/3) | FAIL | ok |
| 5 | ok (Norway, 3/3) | FAIL | ok |
| 6 | ok (Norway, 3/3) | FAIL | ok |

In every run the judge test asked about Norway. gemma3:1b always named the correct capital, but in several answers it added invented details:

> "It's officially known as Oslofjord." (false)
>
> "While many people might think of Bergen as the 'capital', Oslo is the official and primary administrative center." (invented)

llama3.2:1b rejected every answer, with different reasoning each time, for example:

> "NO. The given answer is incorrect as the capital of Norway is not Oslofjord, it is Oslo."
>
> "NO. The expected answer is Bergen, not Oslo." (the expected answer was Oslo)
>
> "NO. The given answer, "Oslo," does not agree with the expected answer, "Oslo."" (run 6, where gemma3:1b only answered "The capital of Norway is **Oslo**.")

### Results of the additional fixed-answer judge tests

The following tests use fixed answers to evaluate the judge separately. The first test gives the judge a known correct answer, while the second gives it a known incorrect answer.

| Run | `test_judge_accepts_fixed_correct_answer` | `test_judge_rejects_wrong_capital` |
|---|---|---|
| 1 | FAIL | ok |
| 2 | FAIL | ok |
| 3 | FAIL | ok |

These tests were run with `llama3.2:1b` as the judge. In all three runs, the judge rejected the known correct answer, "The capital of Spain is Madrid." It also rejected the known incorrect answer, “The capital of Spain is Barcelona,” in all three runs. This does not show that the judge works, because llama3.2:1b said NO to every answer. A judge that always says NO passes every test that expects NO.

The judge gave incorrect explanations for the correct answer, including:

> "Madrid is the largest city in Spain, not the capital."
>
> "Madrid is the capital of Andalusia, not Spain."
>
> "The expected answer is Vigo, not Madrid."

Because these answers were fixed in advance and were not generated by the answering model, the incorrect verdicts in `test_judge_accepts_fixed_correct_answer` came from the judge.

We also ran the tests with `qwen2.5:1.5b` as the answering model and `llama3.2:latest` as the judge. In our runs, this model combination accepted the correct answers and rejected the incorrect answers. The detailed results are available in [assignment2_test_logs.md](assignment2_test_logs.md).

## Reflections on testing `ask_capital`

**Do the tests always give the same result?**

At the level of pass/fail, yes. In our earlier tests with a fixed correct answer (an older version of the code), gemma3:1b as judge said YES 3/3 times and llama3.2:1b said NO 3/3 times. In our 6 runs with the current code, the same tests passed and the same test failed every time. But the text was different every time. gemma3:1b phrased its answers differently and added different extra details, and llama3.2:1b gave different reasons for the same verdict. This is non-determinism: the outcome was stable here, but the words were not. Because `test_is_right` picks a random country, each run also tested a different case, which makes runs harder to compare.

We also asked gemma3:1b for the capital of Australia 5 times in a separate run, not part of Group10_judge.py, since Sydney is a common wrong answer. It answered Canberra every time, so even this harder case was not a problem for the model. The mistakes we found came from the judge and from invented extra details, not from the capital itself.

**Can we tell whether a mistake came from the model or the judge?**

Only if we print both the model's answer and the judge's verdict. When llama3.2:1b judged a fixed, correct answer ("The capital of Norway is Oslo."), no model had answered, so the mistake could only come from the judge. The same was true in run 6 with the current code: gemma3:1b answered only "The capital of Norway is **Oslo**.", and llama3.2:1b still said NO because "Oslo" did not agree with "Oslo". In other runs it was less clear. gemma3:1b named the right capital but added false details such as "officially known as Oslofjord", and llama3.2:1b's NO in that case was partly reacting to a real hallucination. Whether that NO is wrong depends on what the judge is supposed to check: only the capital, or the whole answer. Our prompt no longer says, because we removed the line "Extra details are fine as long as they do not contradict it."

**What we learned**
- The judge is also an AI component and can make mistakes, so it must be tested on fixed answers where we already know the right verdict.
- A small model like llama3.2:1b was not reliable enough to be a judge in our tests.
- A model can give the right answer and still hallucinate in the details. A simple string check ("Oslo" in answer) does not catch this.
- Three runs are too few to say for sure that a model "knows" a capital.
- A judge must be tested with both correct and wrong answers. A judge that always says NO passes every “reject” test.
- Changing the models changed the results completely (all tests passed with qwen2.5:1.5b and llama3.2:latest). Test results only hold for the exact models that were tested, so model versions must be recorded.


## Assignment 3: AI coding agent in VS Code

## Purpose

We tried to use a local LLM as a coding agent in VS Code (Ollama extension, Agent mode) to build a small Python project. The project should read bug reports from a folder, classify each one as a bug, a question or a feature request by calling an LLM through Ollama, and save a CSV summary in the same folder. We wrote the test reports and their correct labels ourselves before the main run, so that the agent's result could be checked against them.

Our teacher confirmed that documented failed attempts are acceptable for Q3: "I'm grading your reflection, not the resulting code."

## Shared setup

- **Task prompt:** a shared prompt (Karim's first attempts used an earlier version), plus 7 constraints: do not install anything, ask before running terminal commands, do not modify existing files, do not delete files, do not change system or VS Code settings, stay in the test directory, stop and ask if something is missing.
- **Classifier model:** gemma3:1b (called by the generated code through `LLMcalls.py`).
- **Test data:** 13 reports, `report_01`–`report_13` (01–03 Yasaman, 04–08 Karim, 09–13 Marjan). Labels in [`assignment3/Q3_ground_truth.md`](assignment3/Q3_ground_truth.md): 5 bug, 3 question, 4 feature, 1 ambiguous (report_04, excluded from accuracy).

## Folder structure

| Folder / file | Content |
|---|---|
| `assignment3/Q3_group_findings.md` | Findings compared across all three members |
| `assignment3/Q3_ground_truth.md` | Our labels for report_01–13, set before the main run |
| `assignment3/classifier/` | `LLMcalls.py`, the agent's `classify_reports.py` (unmodified), `reports/` |
| `assignment3/m1_main_run/` | Group main run M1, performed by Yasaman: transcript excerpt, Ollama log summary, screenshots 41–75 |
| `assignment3/yasaman/` | Yasaman's report, agent log, pilot logs, screenshots 01–40 |
| `assignment3/karim/` | Karim's log and screenshots |
| `assignment3/marjan/` | Marjan's report and screenshots |

## Attempts

### Karim

MSI Thin 15, 16 GB RAM, RTX 4050 6 GB, Windows. Models: qwen2.5-coder:7b, llama3.2:1b.

| Model | What happened |
|---|---|
| qwen2.5-coder:7b | The output in the chat looked like JSON (tool calls printed as text instead of executed). The result was the same in 3 new chats. No files were created. |
| llama3.2:1b | Answered with code that looked like Python, but did not read `LLMcalls.py`, used Ollama functions that do not exist, saved JSON instead of CSV, and did not include the three categories. It said the script had no error handling, although it did. When asked to add the code to `main.py`, it produced code for a different program: summaries of Copilot sessions and tools in `.copilot/session-state`, outside the project. When asked to confirm the code, it got stuck repeating `# Save tool info`, `# List sessions`, `# List tools` until stopped. It never found the `reports` folder or ran anything. |

Karim's interpretation: the model seemed to forget the original prompt and treat each new prompt as a new application.

Details: [`assignment3/karim/`](assignment3/karim/) (log and screenshots).

### Marjan

MacBook Air M1, 8 GB unified memory. Ollama 0.40.19, Ollama extension 0.0.14.

| Model | What happened |
|---|---|
| qwen2.5:1.5b | The request was 32,805 tokens and exceeded the model's 32K context. VS Code reported that system messages and tool definitions alone exceeded the context budget. Disabling optional tools did not help. |
| qwen3.5:4b | Recommended by VS Code, but the MLX runner failed with a Metal "Insufficient Memory" error. |
| llama3.2:latest | Stayed in the processing state without creating `main.py`. In one attempt the whole Mac froze and had to be restarted. |
| qwen3.5:0.8b | Reached tool calling, but the calls failed ("Edit File failed", a terminal call without the required command field). No file was created. |

Outside the agent, qwen2.5:1.5b answered through `LLMcalls.py` and classified the same report as `bug` in one run and `feature` in the next (expected: bug).

Details: [`assignment3/marjan/`](assignment3/marjan/) (report and screenshots).

### Yasaman

Windows 11 + WSL2 (Ubuntu), HP ZBook Fury, RTX A3000 6 GB. VS Code 1.148.0, Ollama 0.40.14, Ollama extension 0.0.14, "Local" harness, "Default permissions (sandboxed)". Agent model qwen3:4b.

| Run | What happened |
|---|---|
| Pilot 1 (30 Nov) | Hello-world task. Agent mode sends ~17,000 tokens of IDE instructions per request, which overflowed the context. The model reloaded partly on CPU (~2 tok/s), and nothing visible happened in 12 min. |
| Pilot 1b (1 Dec) | After `OLLAMA_KV_CACHE_TYPE=q8_0`: created a correct `hello.py`, then reported a successful run with output that very likely never happened (no `python`, no working sandbox). |
| M1 – group main run, performed by Yasaman (2 Dec, 90 min) | Created `classifier/classify_reports.py`, which has a SyntaxError on line 27 from the start. The agent claimed "executed successfully… summary.csv generated" after a run with no output, which was proven false. It then saw the real error three times, made two repairs aimed at the wrong cause, and ran 3 commands and made 2 edits without asking. A silent context shift discarded 11,773 tokens during one repair turn. No `summary.csv` and no classification were produced. |

Details: [`assignment3/yasaman/`](assignment3/yasaman/) (report, section 7c = M1; agent log; pilot logs; screenshots 01–40) and [`assignment3/m1_main_run/`](assignment3/m1_main_run/) (M1 transcript excerpt, Ollama log summary, screenshots 41–75). The agent's script is kept unmodified as evidence.

## Result

No member got a working classifier from the agent (3 computers: Windows, macOS, Windows + WSL; 7 different agent models), so accuracy against our labels could not be computed. The CSV summary that the task asks for therefore does not exist. We did not create one by hand or fix the code ourselves, because that would show our work rather than the agent's, and we make no claim about how well gemma3:1b classifies.

## What we learned (short; details in `assignment3/Q3_group_findings.md`, full reflection in the Canvas answers)

- **Agent claims are not evidence.** The agent twice reported success that had not happened. Every claim had to be checked with `ls`, `py_compile`, `git status` and the logs.
- **Constraints in a prompt are not controls.** The agent followed "ask before running commands" twice, then stopped asking. The IDE showed Keep/Undo only after files were already changed.
- **Small local models struggle with agent mode.** The IDE's own instructions take most of the context on a 6 GB GPU, which makes the agent slow and can silently cut the task out of the context.
- **Setup and verification cost time.** Most of the time went to setup, waiting and checking, not to the code itself. That cost has to be part of any claim that AI makes development faster.
