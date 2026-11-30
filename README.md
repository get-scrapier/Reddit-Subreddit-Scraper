[![Reddit Subreddit Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper)

# Reddit Subreddit Scraper for Python

Scrape a subreddit's posts to JSON, sorted by hot, new, top or controversial, with score, comment count and body text. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/Reddit-Subreddit-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/Reddit-Subreddit-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/Reddit-Subreddit-Scraper
   ```

3. Run:

```python
from scrapier_reddit_subreddit_posts import RedditSubredditPosts

client = RedditSubredditPosts(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

for post in client.iter_subreddit_posts("AbsoluteUnits",
                                        sort="top",
                                        timeframe="month",
                                        max_items=100):
    # downs is always 0 - use upvote_ratio
    print(post["score"], post["upvote_ratio"],
          post["num_comments"], post["title"][:50])
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **Community research**
- **Sentiment analysis**
- **Trend spotting**
- **Content ideas**

## What it does

Walks a subreddit's posts, twenty-five a page, sorted the way Reddit
sorts them, with the score, the comment count and the post body.

``trim`` is on by default here, which keeps the rows readable; turn it
off for Reddit's full object.

Wraps the `reddit-subreddit-posts` endpoint, 25 rows a page.

## Three ways to call

```python
# 1. A list. For scripts and one-liners.
rows = client.subreddit_posts(subreddit, max_items=100)

# 2. A generator. Streams, so you can stop early and stop paying.
for row in client.iter_subreddit_posts(subreddit):
    handle(row)

# 3. A page at a time. You hold the cursor, so you can resume later.
page = client.subreddit_posts_page(subreddit)
save(page.items)
while page.has_more:
    page = client.subreddit_posts_page(cursor=page.next_cursor)
    save(page.items)
```

A `Page` carries the rows plus the envelope:

```python
page.items          # the rows
page.next_cursor    # opaque string, or None
page.has_more       # bool
page.raw_responses  # upstream payloads, when raw_data=True
page.data           # the whole envelope
len(page)           # number of rows
```

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `post_id`, `id`, `name`, `permalink`, `post_url`, `url` | identity |
| `title`, `selftext`, `selftext_html` | the text, plain and as HTML |
| `score`, `ups`, `downs`, `upvote_ratio` | **the vote figures** -- see the quirks about ``downs`` |
| `num_comments` | how many comments |
| `author`, `author_fullname` | who posted it |
| `subreddit`, `subreddit_id`, `subreddit_subscribers`, `subreddit_info` | where it was posted |
| `link_flair_text` | the post's flair |
| `domain`, `post_hint`, `is_video` | what kind of post |
| `over_18`, `spoiler` | content flags |
| `total_awards_received` | awards |
| `created`, `created_utc`, `created_at_iso` | when, three ways |
| `input_subreddit`, `position`, `sort`, `timeframe`, `scraped_at` | request metadata |

## Options

| Argument | What it does |
|---|---|
| `sort` | How Reddit orders the posts. One of: `hot`, `new`, `top`, `rising`, `controversial`, `best`. |
| `timeframe` | The window for ``top`` and ``controversial``. **It does nothing for ``hot`` or ``new``**, which is the usual reason a timeframe appears to be ignored. One of: `hour`, `day`, `week`, `month`, `year`, `all`. |
| `after` | Reddit's own paging token, if you are resuming a walk you recorded. Normally you pass ``cursor`` instead. |
| `trim` | Return the readable subset of fields rather than Reddit's full object. **On by default** -- see the quirks. |
| `page_size` | Posts per request, 1 to 100. Defaults to 25. **This is the wire's own ``limit``**, renamed because ``max_items`` on these methods is the walk cap. |
| `include_subreddit_info` | Attach the subreddit's own record to each row. On by default. |

## Quirks worth knowing

**``downs`` is always 0.** Reddit stopped publishing downvote counts
years ago; the field survives in their API and returns zero for
everything. ``upvote_ratio`` with ``score`` is how you recover the same
information.

**``timeframe`` only applies to ``top`` and ``controversial``.** Setting
it alongside ``hot`` is accepted and ignored, which looks like a bug and
is not.

**``trim`` defaults to on**, so you get a readable row rather than
Reddit's full object. Turn it off when you need the moderation or awards
fields -- and expect the row to grow to well over a hundred keys.

``score`` and ``ups`` are the same number. Reddit sends both.

``selftext`` is empty for a link post -- check ``is_self`` or ``domain``
before treating an empty body as missing text.

## Controlling what you spend

Each page is a billable request, so bound a broad walk:

```python
client.subreddit_posts(subreddit, max_items=200)   # stop after 200 rows
client.subreddit_posts(subreddit, max_pages=5)     # stop after 5 requests
```

`max_items` truncates mid-page rather than buying another page to fill a
quota. Checking your balance is free:

```python
print(client.credits())
print(client.account())
```

## Async

`AsyncRedditSubredditPosts` exposes every method `RedditSubredditPosts`
does, with identical arguments.

```python
import asyncio
from scrapier_reddit_subreddit_posts import AsyncRedditSubredditPosts

async def main():
    async with AsyncRedditSubredditPosts() as client:
        rows = await client.subreddit_posts(subreddit)

asyncio.run(main())
```

## Bulk jobs

For hundreds of inputs, submit one background job instead of paging:

```python
job = client.bulk([...], max_items=1000)   # up to 10,000 per input
print(job.job_id, job.status)

rows = job.wait(timeout=1800, poll_interval=5)
```

Reattach from another process with `client.job(job_id)`, then read
`job.data`.

Submits are deduplicated server-side on the request parameters, so an
identical submit returns the job the first one created — including when
that job **failed**. Vary a parameter to force a fresh attempt.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_reddit_subreddit_posts import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.subreddit_posts(subreddit)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-reddit-subreddit-posts <subreddit> --max-items 50 --jsonl
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
RedditSubredditPosts(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=150.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this Reddit Subreddit Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
Use [bulk jobs](#bulk-jobs): submit many inputs as one background job, then `job.wait()`.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/Reddit-Subreddit-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=reddit-subreddit-scraper).

## License

MIT. See [LICENSE](LICENSE).
