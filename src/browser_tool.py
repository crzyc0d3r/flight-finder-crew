"""Headless-browser tool for loading JavaScript-heavy pages.

Uses Browserbase (https://www.browserbase.com) with Playwright to render a
page remotely and return its text content. Requires the BROWSERBASE_API_KEY
and BROWSERBASE_PROJECT_ID environment variables (placeholders — see README).
"""

import os

from browserbase import Browserbase
from crewai.tools import tool
from playwright.sync_api import sync_playwright


@tool("Browserbase tool")
def browserbase_tool(url: str) -> str:
    """Load the given URL in a remote headless browser and return page text."""
    bb = Browserbase(api_key=os.environ["BROWSERBASE_API_KEY"])
    session = bb.sessions.create(project_id=os.environ["BROWSERBASE_PROJECT_ID"])

    with sync_playwright() as playwright:
        browser = playwright.chromium.connect_over_cdp(session.connect_url)
        page = browser.contexts[0].pages[0]
        page.goto(url, wait_until="networkidle", timeout=60_000)
        content = page.inner_text("body")
        browser.close()

    return content[:20_000]
