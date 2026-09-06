"""Two-agent flight-finding crew: search + summarize.

A Flight Search Agent turns the trip request into a Kayak URL, loads it with
the headless-browser tool, and extracts the top five flights; a
Summarisation Agent condenses the raw details into a readable answer. The
LLM is DeepSeek-R1 served locally by Ollama.
"""

from crewai import LLM, Agent, Crew, Process, Task
from crewai.tools import tool

from .browser_tool import browserbase_tool
from .kayak import kayak_url

llm = LLM(model="ollama/deepseek-r1", base_url="http://localhost:11434")


@tool("Kayak tool")
def kayak_search(departure: str, destination: str, date: str,
                 return_date: str | None = None) -> str:
    """Generate a Kayak flight-search URL for the requested trip."""
    return kayak_url(departure, destination, date, return_date)


flight_search_agent = Agent(
    role="Flights researcher",
    goal="Find the five best flight options for the requested trip",
    backstory=(
        "An expert at searching flight aggregators, reading busy results "
        "pages, and pulling out airlines, times, stops, and prices."
    ),
    tools=[kayak_search, browserbase_tool],
    llm=llm,
    verbose=True,
)

summarize_agent = Agent(
    role="Travel assistant",
    goal="Present flight options clearly and concisely",
    backstory=(
        "A concise travel assistant who turns raw flight listings into a "
        "clean comparison a traveller can act on."
    ),
    llm=llm,
    verbose=True,
)

search_task = Task(
    description=(
        "Search flights for this request: {request}. Build the Kayak URL "
        "with the Kayak tool, load it with the Browserbase tool, and "
        "extract the top 5 flights with airline, departure/arrival times, "
        "number of stops, and price."
    ),
    expected_output="A list of the top 5 flights with airline, times, stops, and price.",
    agent=flight_search_agent,
)

summarize_task = Task(
    description=(
        "Summarize the flight options for the traveller. Rank them, note "
        "the cheapest and the fastest, and keep it under 200 words."
    ),
    expected_output="A short ranked summary of the 5 flights.",
    agent=summarize_agent,
    context=[search_task],
)


def build_crew() -> Crew:
    return Crew(
        agents=[flight_search_agent, summarize_agent],
        tasks=[search_task, summarize_task],
        process=Process.sequential,
        verbose=True,
    )


def find_flights(request: str) -> str:
    return str(build_crew().kickoff(inputs={"request": request}))
