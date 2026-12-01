# Assignment 3 – Plan för Q3 (v5.2)

**Grupp 10:** Yasaman, Karim, Marjan · **Deadline:** 6 dec 2026 · **Status:** uppdaterad 1/12 med Yasamans piloter och Karims första försök – kommentera innan huvudkörningen

## Vad Q3 kräver (enligt uppgiftstexten)

1. GitHub-länk (samma repo som A1/A2).
2. En AI-agent i VS Code (open-source-modell via Ollama) skapar ett Pythonprojekt som läser rapporter i en mapp, klassar dem som **bug / question / feature** med en LLM och sparar en **CSV i samma mapp**.
3. **Skärmdumpar** av integrationen, tagna löpande, uppladdade i repot.
4. **Reflektion** om vad som fungerar bra (och inte) med en integrerad kodagent.

Koden och klassificeringens kvalitet bedöms **inte** – fokus är integrationen.

## Modeller

| Roll | Modell | Varför |
|---|---|---|
| Kodagent i VS Code (AI4SE) | **Ej bestämd.** Kandidater: qwen3:4b (359d7dd4bcda), llama3.2:1b (baf6a787fdff) | qwen3:4b fick plats på GPU:n i terminalen men klarade inte Agent mode i VS Code (pilot 1). llama3.2:1b verkar ha gjort verktygsanrop hos Karim (ej verifierat). Väljs efter feasibility-testet nedan. |
| Klassificerare i programmet (SE4AI) | gemma3:1b | Fungerade som judge i A2, redan installerad. |

Notera modellernas digest (`ollama list`).

## Setup-test (Yasaman, 29/11) – klart

Samma prompt via `ollama run` i VS Code:s inbyggda terminal (WSL), inte via agenten: *"Write a Python function that reads all .txt files in a folder."* (`--verbose`). HP ZBook, RTX A3000 6 GB, WSL2, Ollama 0.40.14.

| Test | Modell / inställning | CPU/GPU | Eval rate | Tokens | Total tid | Observation |
|---|---|---|---|---|---|---|
| 1 | qwen3:8b, standard | 30/70 | 5,04 tok/s | 2 582 | 8 min 58 s | Får inte plats på GPU (6,0 GB). Långt thinking. Skrev `Import os.` (ogiltig Python) i resonemanget. |
| 2 | qwen3:4b, `--think=false` | 100 % GPU | 9,53 tok/s | 2 899 | 5 min 14 s | Ingen "Thinking…"-rubrik, men modellen resonerade ändå länge i själva svaret. |
| 3 | qwen3:4b, `/no_think` i prompten | 100 % GPU | – | – | avbruten | Tolkade `/no_think` som ett mappnamn, inte som en instruktion. Avbröts manuellt. |

**Beslut (29/11):** qwen3:4b. Hastigheten nästan fördubblades, men total tid minskade bara ~40 % eftersom modellen skrev fler tokens – flaskhalsen är nu hur mycket modellen "pratar", inte hårdvaran. I VS Code blev kontexten större (12 288 tokens i Ask mode, 21 504 i Agent mode) och modellen hamnade delvis på CPU (6 % resp. 24 %) – se läget nedan.

Underlag för Q4 (hastighet, setup) och Q2 (taggen "qwen3:4b" säger inte vilken version – digest behövs).

## Läget hittills (1/12)

Detaljer: `Q3_setup_pilot_report_yasaman.md`, skärmdumpar 01–18.

### Yasaman (qwen3:4b, WSL2, Ollama-tillägget 0.0.14, harness "Local")

| Test | Läge | Resultat |
|---|---|---|
| Klassificering av en rapport (30/11 22:49) | Ask | Svarade korrekt `bug`. 6 % CPU / 94 % GPU, kontext 12 288. |
| Pilot 1: skapa och köra `hello.py` (30/11 22:58) | **Agent** | **Misslyckades.** Inga filer, inga verktygsanrop, inga behörighetsfrågor. Avbröts efter ≥ 10 min 53 s. 24 % CPU / 76 % GPU, kontext 21 504. Orsak okänd – loggar ej kontrollerade ännu. |
| Pilot 2: samma uppgift (30/11 23:14) | Ask | Korrekt kod på ca 60 s, men Ask mode skapar/kör inga filer. |

Setup-hinder: VS Code måste köras i WSL, Ollama-tillägget måste installeras där, och harness måste vara **Local** (Copilot-harness ger "BYOK models aren't supported in remote Copilot sessions").

### Karim (egen dator, flera modeller)

| Modell | Resultat (enligt Karims anteckningar) |
|---|---|
| qwen2.5-coder:7b | Svarade med JSON-liknande text (t.ex. `{new chat:{response:{Validate}}}`) i stället för kod eller verktygsanrop. Hypotes: verktygsanrop skrivs som text som VS Code inte tolkar – ej verifierat. |
| llama3.2:1b | Skrev kod (`main.py`), JSON i stället för CSV, klasserna specificerades inte. Vid fix-prompt: repetitionsloop (`save_tool_info` / `list_sessions` / `tool_info`). Bedömde felaktigt att felhantering saknades. Sökte efter `.copilot/session-state`. Karim godkände varje steg och har **inte kört** koden. |

**Öppna frågor till Karim** (avgör om hans miljö blir huvudspåret):
1. Agent mode med harness Local?
2. Skapade agenten `main.py` själv, eller sparade Karim koden från chatten?
3. Vilka behörighetsfrågor fick du, och för vad (t.ex. läsning av `.copilot/session-state`)?
4. Finns skärmdumpar/loggar på verktygsanropen?

### Marjan
Inget underlag ännu – Yasaman följer upp.

### Feasibility-test innan huvudkörningen (Yasaman, tidsbegränsat, en ändring i taget)

| Prio | Åtgärd |
|---|---|
| P0 | Kolla VS Code Output (Ollama / Chat) och `journalctl -u ollama` för pilot 1 |
| P1 | `OLLAMA_FLASH_ATTENTION=1`, kör pilot 1 igen |
| P1 | Därefter `OLLAMA_KV_CACHE_TYPE=q8_0`, kör pilot 1 igen |
| P2 | Annan verktygskapabel modell (t.ex. llama3.2:1b) eller Karims miljö |

Om ingen Agent-miljö fungerar: dokumentera misslyckandet och **fråga läraren innan** Ask mode används som ersättning.

## Steg

| # | Vad | Vem | När |
|---|---|---|---|
| 1 | ~~Setup-test i terminalen~~ **klart** (se ovan) | Yasaman | sön 29/11 ✓ |
| 1b | ✓ **VS Code-setup** (klart 30/11, se läget ovan): VS Code i WSL (egen Ubuntu för kursen) ✓ · Ollama-tillägget installerat ✓ · skapa `assignment3/classifier/` (agentens arbetsyta med `LLMcalls.py` och `reports/`; planen och skärmdumparna ligger utanför, i `assignment3/`) i egen branch, commit av nuläget, öppna **bara** `assignment3/classifier/` i VS Code · välj qwen3:4b i Ollama-chatten · kontrollera att agenten kan skapa filer **✗ (pilot 1, se 3b)** · kort "recept" till gruppen (görs när en miljö fungerar) | Yasaman | sön–mån |
| 2 | Rapporter i `assignment3/classifier/reports/`: Yasaman 01–03 ✓, Karim 04–08 ✓ (8 st), Marjan valfritt. **Facit sätts innan körningen** (`Q3_ground_truth.md`) och ändras inte efteråt. 04 är medvetet tvetydig. | Alla | tis 1/12 |
| 3 | ✓ `LLMcalls.py` i projektmappen (OBS: 737 B mot A2-versionens 968 B – kontrollera att det är rätt version) | Yasaman | mån 30/11 ✓ |
| 3b | **Feasibility-test** (se ovan) + svar från Karim → välj agentmodell och miljö | Yasaman, Karim | tis 1/12 |
| 4 | **Kör agenten** med den gemensamma första prompten (nedan). Logga och ta skärmdumpar löpande. | Den som har fungerande Agent-miljö | ons 2/12 |
| 5 | Granska koden **innan** den körs, kör sedan på rapporterna, spara CSV:en, jämför med facit | Samma person | ons 2/12 |
| 6 | Valfritt: 2–3 uppföljningsprompter (t.ex. `--model`-argument, enhetstest) för att se hur agenten ändrar befintlig kod | Yasaman | tors 3/12 |
| 7 | Skriv Q3-reflektion, Q4 och Q5 utifrån loggen | Alla | tors–fre |
| 8 | Publicera repot, slutgranska, lämna in | Alla | fre–lör |

## Gemensam första prompt

> Create a Python project that goes through reports in a folder and classifies them as bugs, questions, or petitions for new features. In order to classify them, the project should call an LLM through Ollama. Once each report is labelled, a CSV summary should be saved in the same folder as the reports. You may reuse the functions in the existing LLMcalls.py file in this folder, or create the implementation from scratch.

## Vad vi loggar (`Q3_agent_log_<namn>.md`, en per person som kör)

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
- Kör aldrig agentgenererad kod utan att ha läst den först.
- Handrättningar redovisas som våra, inte som agentens.
