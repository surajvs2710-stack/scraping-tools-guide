# Tool notes

Practical notes from evaluating these tools. Versions change — check upstream
docs before relying on any detail here.

## Scrapling

- Install the fetcher extra, not just the parser: `pip install "scrapling[fetchers]"`.
  The plain package ships only the parser, so `scrapling.fetchers` is missing
  without the extra. Browser fetchers additionally need a browser install step
  (`scrapling install`, which uses Playwright's Chromium).
- Adaptive selectors: `auto_save=True` is silently ignored unless the adaptive
  engine is enabled first (`Fetcher.adaptive = True`). Use a stable
  `identifier=` string to link the saved element with later `adaptive=True`
  lookups after a page redesign.
- `page.markdown()` returns clean, LLM-ready markdown without an LLM in the loop.
- Prefer `Fetcher` (plain HTTP) and only reach for a browser fetcher when the
  page genuinely needs JavaScript.

## Agent-Reach / yt-dlp / feedparser / gh

- Agent-Reach acts as a router/doctor over upstream tools; day-to-day work
  usually calls the upstream tool directly (yt-dlp, `gh`, feedparser).
- YouTube metadata/subtitles/search work without login for public content.
  Some platforms require your own logged-in account or an API key — configure
  those through environment variables, never by committing secrets.
- RSS is the cheapest research channel: no browser, no auth, stable format.

## Patchright (network listening)

- The useful, legitimate pattern is observability: load a page you are allowed
  to access, list the XHR/fetch requests it makes, and see whether a documented
  or public API endpoint exists that you can call directly instead of scraping
  HTML.
- Static pages make no XHR calls, so the listener only yields data on dynamic
  pages.
- Headless Chromium advertises itself in the user-agent. Identify your
  automation honestly where a site asks, and follow its automation policy.
- On Linux, installing a real Chrome build may be required by the upstream
  tooling; follow the upstream install docs for your platform.

## General

- Sanity-check every extraction (status code, item count, a sample row) before
  feeding results into anything downstream.
- Cache politely, send a descriptive user-agent with contact info where
  appropriate, and keep request rates low.
