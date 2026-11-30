"""
CrewAI Travel Planner Agent
---------------------------
Type a city, and a Travel Planner agent suggests 3 places to visit there.

Before running, put your key in a .env file (never commit it), or set these
environment variables (never hard-code your key):
    macOS / Linux:
        export OPENAI_API_KEY="your-key"
        export MODEL="openai/gpt-4o-mini"
    Windows (PowerShell):
        $env:OPENAI_API_KEY="your-key"
        $env:MODEL="openai/gpt-4o-mini"

Run:
    python travel_planner.py
"""

import os
import sys

from crewai import Agent, Task, Crew
from dotenv import load_dotenv  # installed together with crewai

# Load OPENAI_API_KEY and MODEL from the .env file next to this script, if present.
load_dotenv()


# 1. Check the environment first, so a missing key gives a clear message
#    instead of a long error from deep inside the library.
if not os.getenv("OPENAI_API_KEY"):
    sys.exit("OPENAI_API_KEY is not set. Set it as an environment variable and try again.")

model_name = os.getenv("MODEL", "openai/gpt-4o-mini")


# 2. Ask the user for a city.
city = input("Which city? ").strip()
if not city:
    sys.exit("Please enter a city name.")


# 3. The agent. The backstory tells the model WHO it is writing for:
#    a first-time visitor with limited time who wants short, practical tips.
planner = Agent(
    role="Travel Planner",
    goal=(
        "Suggest the three most worthwhile places to visit in a given city, "
        "each with a short, practical tip a visitor can act on."
    ),
    backstory=(
        "You are an experienced local travel planner who has guided thousands of "
        "first-time visitors. Your travellers have only a day or two, so they want "
        "the must-see places, not a long essay. You always add one practical tip, "
        "such as the best time to go or what not to miss, and you keep every "
        "suggestion to a single short line."
    ),
    llm=model_name,
    verbose=True,
)


# 4. The task. {city} is filled from crew.kickoff(inputs={"city": ...}).
#    expected_output spells out the exact shape, so we get 3 clean lines back.
task = Task(
    description=(
        "Suggest exactly 3 places to visit in {city}. "
        "Pick famous, real places that are actually located in {city}. "
        "For each place, give its name and one short line describing it with a practical tip."
    ),
    expected_output=(
        "Exactly 3 lines and nothing else: no introduction, no headings, no closing remarks. "
        "Each line has the format '<number>. <Place name> - <short description and tip>', "
        "numbered 1 to 3, with each description under 15 words. Example:\n"
        "1. Amber Fort - hilltop fort with mirrored halls, go early"
    ),
    agent=planner,
)


# 5. Assemble the crew and run it.
crew = Crew(agents=[planner], tasks=[task], verbose=True)
result = crew.kickoff(inputs={"city": city})

print("\n" + "=" * 50)
print(f"Top 3 places to visit in {city}")
print("=" * 50)
print(result)
