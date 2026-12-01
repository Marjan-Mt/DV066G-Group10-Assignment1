
### Setup

|  Component   | Specification |
|:------------:|:-------------:|
|   Computer   |  MSI thin 15  |
| Physical RAM |     16 GB     |
|     GPU      |   RTX 4050    |
|     VRAM     |     6 GB      |









### Assignment observations

The first prompts using the model qwen2.5-coder:7b, in the Visual studio code ide however there seemed to be some problems
either with the extension or with the model as all that was displayed from the output looked like JSON this can be observed 
in the picture named assgn3_fail.png.     
Attempts to use this model was conducted with 3 different and new chats but the result was the same for each try.  

Opted to run with llama3.2:1b which seemed to work as it answered and gave outputs that could be assumed 
to be valid python code at a glance.
Inspecting the code reveals it to be unusable for what was prompted, additionally it seems to have mistakenly stored the 
files in a JSON instead of a CSV, and also never specified the classifications in the first prompt,as can be seen in the picture named 
assgn3_5.png it also claimed: 
this script assumes that the Ollama client is already set up and configured. 
Additionally, the script does not handle any exceptions that may occur during the classification process.  
However it already had a basic error handling that is present in line 25 -> line 43.
But following the recommendation and when prompted to add that to the main.py file see picture named assgn_3_llama3_2.png, 
it started to go outside the scope of the project (looking for “.copilot/session-state”), which I assume is a state manager for copilot, 
additionally it tried to make summaries of said sessions and create tool summaries where it identified the tool and meta-data. 
When asked to confirm the code it had generated llama3.2:1b spiralled into what can only be assumed to be a loop caused by some kind of 
recursive token generation where it continued to add 3 repeating patterns of #Save tool info,#List sessions , #List tools which did not end until force stopped.

llama3.2:1b did not work as an integrated agent for this assignment, 
it could not evaluate any code or complete tasks such as finding the report folder in the current directory named reports. 
It had an idea of what python code should look like and it generated code that it assumed api coverage existed for without 
evaluating the LLMcalls.py file.  
Finally it seems to have some type of looping error as it repeats code such as def save_session_summary() where it 
loops for session in sessions in 3 nested loops, along with the big break at the end where it did the infinite pattern 
loop of #Save tool info,#List sessions , #List tools.     
Building on these facts it could be assumed to have forgotten the original prompt and taken each prompt as a new 
application to build instead of applying and modifying the existing one.

### Surprises (quality, speed, setup effort)

The setting up was very easy, when it came to the implementation if I overlook the model used and was to instead use a model such as claude
I could definitively see that it could produce sophisticated code right inside the IDE, with little to no input from the “developer”.  
If ran locally as done in this assignment I can envision bottlenecks caused by hardware which could mean the code generated would be slowly produced, 
however this is without including quality checking and verifying the actual code which would add extra headway.   
Foregoing reviewing the code of the agent should be dissuaded due to risks of the code not working as intended or breaking if new implementations are introduced, 
a question of whether generating more code thanks to GenAI is actually making engineers more efficient and opening up more time if they then have to skim through all the code and look for potential leaks/cracks in the build.