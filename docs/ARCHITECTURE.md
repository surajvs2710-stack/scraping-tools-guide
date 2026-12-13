# Architecture

This is a guide, not a framework. There is no runtime, service or shared
library — just a decision table plus two standalone examples.

```
Question: what do I need?
  ├─ Feed / API exists?        → feedparser / gh / official API (cheapest, stablest)
  ├─ Public video metadata?    → yt-dlp
  ├─ Static HTML page?         → Scrapling Fetcher (+ adaptive selectors)
  ├─ JS-rendered page?         → Scrapling DynamicFetcher
  ├─ Unknown internal API?     → Patchright network listener (observe, then call API)
  └─ Many pages, resumable?    → Scrapling Spider
```

Principles:

1. **API before HTML, HTML before browser.** Each step up costs more and
   breaks more often.
2. **No vendoring.** Upstream tools are installed from upstream, under their
   own licences. This repo only contains original notes and examples.
3. **Secrets stay out.** Credentials come from environment variables at run
   time; nothing secret is stored in the repo.
4. **Verify, don't claim.** Examples print status codes and item counts so a
   failed extraction is obvious.
