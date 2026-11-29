# Assignment 3 – Plan för Q3 (v5.1)

**Grupp 10:** Yasaman, Karim, Marjan · **Deadline:** 6 dec 2026 · **Status:** förslag – kommentera innan vi kör

## Vad Q3 kräver (enligt uppgiftstexten)

1. GitHub-länk (samma repo som A1/A2).
2. En AI-agent i VS Code (open-source-modell via Ollama) skapar ett Pythonprojekt som läser rapporter i en mapp, klassar dem som **bug / question / feature** med en LLM och sparar en **CSV i samma mapp**.
3. **Skärmdumpar** av integrationen, tagna löpande, uppladdade i repot.
4. **Reflektion** om vad som fungerar bra (och inte) med en integrerad kodagent.

Koden och klassificeringens kvalitet bedöms **inte** – fokus är integrationen.

## Modeller

| Roll | Modell | Varför |
|---|---|---|
| Kodagent i VS Code (AI4SE) | **qwen3:4b** (digest 359d7dd4bcda) | Stöder tool calling. Får plats helt på GPU:n (se setup-test). qwen3:8b testades och valdes bort. |
| Klassificerare i programmet (SE4AI) | gemma3:1b | Fungerade som judge i A2, redan installerad. |

Notera modellernas digest (`ollama list`).

## Setup-test (Yasaman, 29/11) – klart

Samma prompt via `ollama run` i VS Code:s inbyggda terminal (WSL), inte via agenten: *"Write a Python function that reads all .txt files in a folder."* (`--verbose`). HP ZBook, RTX A3000 6 GB, WSL2, Ollama 0.40.14.

| Test | Modell / inställning | CPU/GPU | Eval rate | Tokens | Total tid | Observation |
|---|---|---|---|---|---|---|
| 1 | qwen3:8b, standard | 30/70 | 5,04 tok/s | 2 582 | 8 min 58 s | Får inte plats på GPU (6,0 GB). Långt thinking. Skrev `Import os.` (ogiltig Python) i resonemanget. |
| 2 | qwen3:4b, `--think=false` | 100 % GPU | 9,53 tok/s | 2 899 | 5 min 14 s | Ingen "Thinking…"-rubrik, men modellen resonerade ändå länge i själva svaret. |
| 3 | qwen3:4b, `/no_think` i prompten | 100 % GPU | – | – | avbruten | Tolkade `/no_think` som ett mappnamn, inte som en instruktion. Avbröts manuellt. |

**Beslut:** qwen3:4b. Hastigheten nästan fördubblades, men total tid minskade bara ~40 % eftersom modellen skrev fler tokens – flaskhalsen är nu hur mycket modellen "pratar", inte hårdvaran. Kontext är 4096 tokens som standard, vilket kan bli för lite för en agent (bevakas i VS Code).

Underlag för Q4 (hastighet, setup) och Q2 (taggen "qwen3:4b" säger inte vilken version – digest behövs).

## Steg

| # | Vad | Vem | När |
|---|---|---|---|
| 1 | ~~Setup-test i terminalen~~ **klart** (se ovan) | Yasaman | sön 29/11 ✓ |
| 1b | **VS Code-setup:** VS Code i WSL (egen Ubuntu för kursen) ✓ · Ollama-tillägget installerat ✓ · skapa `assignment3/` i egen branch, commit av nuläget, öppna **bara** `assignment3/` i VS Code · välj qwen3:4b i Ollama-chatten · kontrollera att agenten kan skapa filer · skriv ett kort "recept" till gruppen | Yasaman | sön 29/11 |
| 2 | (Tillfälligt: Yasaman lägger 2–3 egna testrapporter i `reports/` så agenten har något att köra på.) Skriv **5 korta rapporter var** (2 bug, 1 question, 1 feature, 1 tvetydig) → 15 st i `assignment3/reports/` | Alla | mån 30/11 |
| 3 | Lägg `LLMcalls.py` (från Beas tutoriaLLM, vår A2-version) i projektmappen | Yasaman | mån 30/11 |
| 4 | **Kör agenten** med den gemensamma första prompten (nedan). Logga och ta skärmdumpar löpande. | Yasaman (andra frivilligt på egen dator) | tis 1/12 |
| 5 | Kör det genererade programmet på rapporterna, spara CSV:en | Yasaman | tis 1/12 |
| 6 | Valfritt: 2–3 uppföljningsprompter (t.ex. `--model`-argument, enhetstest) för att se hur agenten ändrar befintlig kod | Yasaman | ons 2/12 |
| 7 | Skriv Q3-reflektion, Q4 och Q5 utifrån loggen | Alla | tors 3/12 |
| 8 | Publicera repot, slutgranska, lämna in | Alla | fre–lör |

## Gemensam första prompt

> Create a Python project that goes through reports in a folder and classifies them as bugs, questions, or petitions for new features. In order to classify them, the project should call an LLM through Ollama. Once each report is labelled, a CSV summary should be saved in the same folder as the reports. You may reuse the functions in the existing LLMcalls.py file in this folder, or create the implementation from scratch.

## Vad vi loggar (`Q3_agent_log.md`)

- Tid från första prompt till fungerande program.
- Varje prompt vi skickar och vad agenten gjorde (skapade/ändrade filer, körde kommandon, bad om behörighet).
- Fel och hallucinationer – och om agenten rättade dem själv.
- **Varje manuell ändring vi gör** (inget rättas tyst).
- Setup-problem och svarstider (underlag för Q4).
- `git diff` efter varje agentsteg (visar exakt vad agenten ändrade).
- Svarstid i agenten jämfört med terminaltestets baslinje (~9,5 tok/s): skillnaden visar integrationens kostnad.

## Skärmdumpar (minst)

Tillägget installerat · modellval · första prompten · agenten skapar filer · behörighetsdialog (om den visas) · ett fel/en hallucination (om det händer) · programmet körs · CSV:en.

## Vad reflektionen ska svara på

- Vad fungerade **bra** med att agenten sitter i IDE:n (läser mappen, skapar/redigerar filer, kör terminalen) jämfört med att kopiera från en chatbot?
- Vad fungerade dåligt (kvalitet, hastighet, setup)?
- Hur mycket fick vi ingripa?

## Utanför scope (gör bara om tid finns)

Jämförelse av flera klassificerarmodeller, upprepade körningar, accuracy/recall. Inte nödvändigt för Q3, Q4 eller Q5. Detaljerad version finns i `Q3_experiment_plan_v4.md`.

## Regler

- Klassificeraren skrivs av **IDE-agenten**, inte av ChatGPT eller annan extern AI (se kursens sida om akademisk integritet).
- Misslyckanden är giltiga resultat – dokumentera dem.
