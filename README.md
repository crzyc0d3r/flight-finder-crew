# Flight Finder Crew

A multi-agent flight finder: describe a trip in plain language ("SFO to JFK on
2026-09-21") and a two-agent crew builds the Kayak search, loads the
JavaScript-heavy results page in a remote headless browser, extracts the top five
flights, and hands you a ranked summary — all through a Streamlit chat UI, with a
local DeepSeek-R1 model doing the reasoning.

## Why

Most of the useful web — flight aggregators included — has no public API, so an
agent that plans real-world tasks needs a browser. This project shows the minimal
useful shape of that pattern: one agent that owns tools (URL construction +
headless browsing) and extracts structured facts, one agent that owns presentation,
and a local LLM so nothing leaves your machine except the browser session.

## Architecture

```mermaid
flowchart LR
    U[Streamlit chat<br/>app.py] --> S[Flight Search Agent]
    S -->|Kayak tool| K[kayak.py<br/>search URL]
    S -->|Browserbase tool| B[browser_tool.py<br/>remote headless Chromium]
    B -->|page text| S
    S -->|top 5 flights| M[Summarisation Agent]
    M -->|ranked summary| U
    L[(Ollama<br/>deepseek-r1)] -.-> S & M
```

## Code map

| File | Responsibility |
| --- | --- |
| `src/kayak.py` | Pure function turning airport codes + dates into a Kayak search URL |
| `src/browser_tool.py` | CrewAI tool: opens a URL in a Browserbase remote Chromium session via Playwright CDP and returns the rendered page text |
| `src/crew.py` | Defines the LLM (Ollama/DeepSeek-R1), both agents, both tasks, and the sequential crew |
| `app.py` | Streamlit chat interface calling `find_flights()` |
| `tests/test_kayak.py` | Unit tests for the URL builder |

## Setup and run

1. Install dependencies: `pip install -r requirements.txt`
2. Serve the model locally: `ollama pull deepseek-r1 && ollama serve`
3. Set browser credentials (placeholders — get them from your
   [Browserbase](https://www.browserbase.com) dashboard):

   ```bash
   export BROWSERBASE_API_KEY=your-key-here
   export BROWSERBASE_PROJECT_ID=your-project-id
   ```

4. Launch: `streamlit run app.py` and ask for a flight.

Any Ollama-served model works by changing the `model` string in `src/crew.py`;
Playwright + a local Chromium can stand in for Browserbase if you adapt
`browser_tool.py` to `playwright.chromium.launch()`.

## References

- [CrewAI](https://github.com/crewAIInc/crewAI) — agent orchestration
- [Browserbase](https://www.browserbase.com) — headless browser infrastructure
- [Ollama](https://github.com/ollama/ollama) — local model serving
