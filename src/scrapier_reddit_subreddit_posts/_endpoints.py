"""The one endpoint this package wraps: ``reddit-subreddit-posts``.

It is cursor paginated: the cursor locks the input and every filter in.

``ITEMS_KEY`` is the envelope key holding the rows, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
    "BULK_INPUT_KEY",
    "SORT_VALUES",
    "TIMEFRAME_VALUES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``reddit-subreddit-posts`` - Reddit Subreddit Posts.
ENDPOINT = Endpoint(
    slug="reddit-subreddit-posts",
    items_key="posts",
    timeout_sec=90,
    paginated=True,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

#: What the array of inputs is called on the v1 job form.
BULK_INPUT_KEY = "subreddits"

# ── accepted values, so you can validate before spending a request ────

#: ``sort`` - How Reddit orders the posts.
SORT_VALUES: Tuple[str, ...] = ("hot", "new", "top", "rising", "controversial", "best")

#: ``timeframe`` - The window for ``top`` and ``controversial``. **It does nothing for ``hot`` or ``new``**, which is the usual reason a ti
TIMEFRAME_VALUES: Tuple[str, ...] = ("hour", "day", "week", "month", "year", "all")
