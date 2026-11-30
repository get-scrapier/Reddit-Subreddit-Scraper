# Changelog

All notable changes to `scrapier-reddit-subreddit-posts` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `reddit-subreddit-posts` endpoint.

### Added

- `RedditSubredditPosts` and `AsyncRedditSubredditPosts`, with identical surfaces.
- `subreddit_posts`, `iter_subreddit_posts` and `subreddit_posts_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- Accepted values exported as `SORT_VALUES`, `TIMEFRAME_VALUES`, so a caller can validate before spending a request.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-reddit-subreddit-posts` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `subreddit` for the wire's `subreddits`.
- `page_size` for the wire's `limit`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``downs`` is always 0.** Reddit stopped publishing downvote counts
years ago; the field survives in their API and returns zero for
everything. ``upvote_ratio`` with ``score`` is how you recover the same
information.

- **``timeframe`` only applies to ``top`` and ``controversial``.**
Setting it alongside ``hot`` is accepted and ignored, which looks like a
bug and is not.

- **``trim`` defaults to on**, so you get a readable row rather than
Reddit's full object. Turn it off when you need the moderation or awards
fields -- and expect the row to grow to well over a hundred keys.

- ``score`` and ``ups`` are the same number. Reddit sends both.

- ``selftext`` is empty for a link post -- check ``is_self`` or
``domain`` before treating an empty body as missing text.

[0.1.0]: https://github.com/devscraper-007/scrapier-reddit-subreddit-posts/releases/tag/v0.1.0
