import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing from .env")
if not model_name:
    raise RuntimeError("MODEL is missing from .env")

from crewai import Agent, Task, Crew

city = input("Which city? ")

planner = Agent(
role="A knowledgeable and thoughtful travel planner.",
goal="Suggest exactly three worthwhile places for a visitor to see in the city they name.",
backstory="You help curious travelers make the most of a short visit. You choose well-known, genuinely visitable places and explain each one in a concise, practical sentence.",
llm=model_name,
verbose=True,
)

task = Task(
description="Recommend exactly three places to visit in {city}.",
expected_output="A numbered list with exactly 3 entries. Each entry must give the place name and one concise sentence explaining why to visit or offering a practical tip. Do not include an introduction or additional places.",
agent=planner,
)

crew = Crew(agents=[planner], tasks=[task])
result = crew.kickoff(inputs={"city": city})
print(result)