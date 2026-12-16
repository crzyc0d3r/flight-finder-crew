# Flight search with CrewAI

Describe a route and travel date in Streamlit. One CrewAI agent searches Kayak through a remote browser and extracts up to five flights. A second agent ranks and summarizes the results. Both use DeepSeek-R1 through local Ollama.

## Why

Kayak renders results with JavaScript. The browser tool loads the page before
extracting the text for the local model. Search details are sent to the
remote browser and the travel site.

## Architecture

![Flight search with CrewAI workflow from Ollama to kayak.py](docs/architecture.svg)

## Code map

| File | Responsibility |
| --- | --- |
| [`src/kayak.py`](src/kayak.py) | Pure function turning airport codes + dates into a Kayak search URL |
| [`src/browser_tool.py`](src/browser_tool.py) | CrewAI tool: opens a URL in a Browserbase remote Chromium session via Playwright CDP and returns the rendered page text |
| [`src/crew.py`](src/crew.py) | Defines the LLM (Ollama/DeepSeek-R1), both agents, both tasks, and the sequential crew |
| [`app.py`](app.py) | Streamlit chat interface calling `find_flights()` |
| [`tests/test_kayak.py`](tests/test_kayak.py) | Unit tests for the URL builder |

## Setup and run

1. Install dependencies: `pip install -r requirements.txt`
2. Start Ollama if it is not already running (`ollama serve`). In a second
   terminal, run `ollama pull deepseek-r1` and continue with the steps below.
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
