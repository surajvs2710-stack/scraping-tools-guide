# Scraping Tools Guide

By Suraj Singh. A tool-selection guide and small, generic examples for
collecting data from the web responsibly. This repository contains **no
third-party code** — it explains which upstream open-source tool fits which
job, links to each project, and shows minimal usage against practice /
placeholder sites. Install upstream tools from their own repositories and
follow their licences.

## Which tool for which job

| Job | Tool | Why |
|---|---|---|
| Video transcripts, title/search research | yt-dlp (via Agent-Reach) | Mature extractors, subtitle download |
| RSS/Atom feeds | feedparser | Simple, no browser needed |
| GitHub repos/issues | GitHub CLI (`gh`) | Official API client, authenticated |
| Static pages, article text, listings | Scrapling `Fetcher` | Fast HTTP + CSS selectors, adaptive relocation |
| JS-rendered pages you are allowed to access | Scrapling `DynamicFetcher` | Real browser rendering, XHR capture |
| Discovering a page's own API calls | Patchright network listening | Observe XHR/fetch the page itself makes |
| Crawling many pages with pause/resume | Scrapling `Spider` | Built for scale |

## Upstream projects (attribution)

| Project | Upstream | Licence (check upstream) |
|---|---|---|
| Agent-Reach | https://github.com/Panniantong/Agent-Reach | MIT |
| Scrapling | https://github.com/D4Vinci/Scrapling | BSD-3-Clause |
| patchright-enhanced | https://github.com/whaleyxbt/patchright-enhanced | See upstream repo |
| yt-dlp | https://github.com/yt-dlp/yt-dlp | Unlicense / MIT components |

Nothing from those projects is vendored here.

## Examples

- `examples/scrapling_basics.py` — static fetch, adaptive selectors and
  JS-rendered fetch against https://quotes.toscrape.com/ (a site built for
  scraping practice).
- `examples/network_listener.js` — list the XHR/fetch requests a page makes,
  using Patchright, against a URL you pass in.

## Responsible use

- Check a site's terms and `robots.txt` before collecting from it; prefer an
  official API when one exists.
- Respect rate limits. On HTTP 429, back off — do not hammer.
- Only use accounts/credentials that are yours, via environment variables.
  Never commit cookies, tokens or `.env` files.
- This guide does not cover bypassing access controls, paywalls, CAPTCHAs or
  bot protection. If a site blocks automated access, stop and use an
  authorised route.
- Verify extracted data before acting on it.

## Docs

- `docs/ARCHITECTURE.md` — how the pieces fit together
- `docs/TOOL_NOTES.md` — practical notes and gotchas per tool
- `AGENTS.md`, `llms.txt` — guidance for AI coding agents
- `CONTRIBUTING.md`

## Licence

Original text and examples in this repository: Apache-2.0 (see `LICENSE`).
Upstream tools remain under their own licences.
