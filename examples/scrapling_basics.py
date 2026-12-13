"""Scrapling basics against quotes.toscrape.com (a scraping-practice site).

Setup:
    python3 -m venv venv
    ./venv/bin/pip install "scrapling[fetchers]"
    ./venv/bin/scrapling install   # browser for the JS-rendered example

Run:
    ./venv/bin/python examples/scrapling_basics.py
"""
import time


def section(name):
    print(f"\n{'=' * 10} {name} {'=' * 10}", flush=True)


def static_fetch():
    """Plain HTTP + CSS selectors."""
    from scrapling.fetchers import Fetcher

    section("Static Fetcher")
    t0 = time.time()
    page = Fetcher.get("https://quotes.toscrape.com/")
    print(f"status={page.status} in {time.time() - t0:.1f}s")
    quotes = page.css(".quote .text::text").getall()
    authors = page.css(".quote .author::text").getall()
    print(f"extracted {len(quotes)} quotes")
    for quote, author in list(zip(quotes, authors))[:3]:
        print(f"  - {quote[:55]}... -- {author}")


def adaptive_parsing():
    """Save a selector, then relocate it after a simulated redesign."""
    from scrapling.fetchers import Fetcher

    section("Adaptive parsing")
    Fetcher.adaptive = True  # required: enables the adaptive engine
    page = Fetcher.get("https://quotes.toscrape.com/")
    saved = page.css(".quote", identifier="quotes", auto_save=True)
    print(f"saved {len(saved)} elements under identifier 'quotes'")
    # Simulate a redesign: the original selector no longer exists.
    found = page.css(".quote-card-v2", identifier="quotes", adaptive=True)
    print(f"broken selector + adaptive=True relocated {len(found)} elements")
    if found:
        print("relocated text:", found[0].css(".text::text").get()[:55])


def dynamic_fetch():
    """JS-rendered page (empty without JavaScript)."""
    from scrapling.fetchers import DynamicFetcher

    section("DynamicFetcher (JS-rendered)")
    t0 = time.time()
    page = DynamicFetcher.fetch(
        "https://quotes.toscrape.com/js/",
        headless=True,
        timeout=90000,
        network_idle=True,
    )
    print(f"status={page.status} in {time.time() - t0:.1f}s")
    quotes = page.css(".quote .text::text").getall()
    print(f"JS-rendered quotes extracted: {len(quotes)}")
    if quotes:
        print("first:", quotes[0][:60])


if __name__ == "__main__":
    static_fetch()
    adaptive_parsing()
    dynamic_fetch()
    print("\nAll examples completed.")
