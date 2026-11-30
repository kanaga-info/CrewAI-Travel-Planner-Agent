# CrewAI Travel Planner Agent

A single CrewAI agent that takes a city name and suggests 3 places to visit there.

## Setup

```bash
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Set your API key and model as environment variables (the key is never stored in the code):

```bash
# macOS / Linux
export OPENAI_API_KEY="your-key"
export MODEL="openai/gpt-4o-mini"

# Windows (PowerShell)
$env:OPENAI_API_KEY="your-key"
$env:MODEL="openai/gpt-4o-mini"
```

## Run

```bash
python travel_planner.py
```

Example:

```
Which city? Jaipur
1. Amber Fort - hilltop fort with mirrored halls, go early
2. Hawa Mahal - the pink facade, best in morning light
3. City Palace - royal courtyards and a textile museum
```

## How it works

- **Agent**: a Travel Planner whose backstory says it writes for first-time visitors with little time, so it keeps answers short and practical.
- **Task**: asks for exactly 3 places in `{city}`; `expected_output` fixes the format to 3 numbered one-line suggestions.
- **Crew**: runs the agent on the task with `crew.kickoff(inputs={"city": city})`, which fills the `{city}` placeholder.
