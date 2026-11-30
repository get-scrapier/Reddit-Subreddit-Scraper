"""Official Python client for the Scrapier ``reddit-subreddit-posts`` endpoint.

Scrape a subreddit's posts by hot, new, top or controversial.

Walks a subreddit's posts, twenty-five a page, sorted the way Reddit
sorts them, with the score, the comment count and the post body.

``trim`` is on by default here, which keeps the rows readable; turn it
off for Reddit's full object.

::

    from scrapier_reddit_subreddit_posts import RedditSubredditPosts

    client = RedditSubredditPosts(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for post in client.iter_subreddit_posts("AbsoluteUnits",
                                            sort="top",
                                            timeframe="month",
                                            max_items=100):
        # downs is always 0 - use upvote_ratio
        print(post["score"], post["upvote_ratio"],
              post["num_comments"], post["title"][:50])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncRedditSubredditPosts` is the same surface, awaited.

One package per endpoint: this one wraps ``reddit-subreddit-posts`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY, SORT_VALUES, TIMEFRAME_VALUES
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncRedditSubredditPosts
from .client import RedditSubredditPosts
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "RedditSubredditPosts",
    "AsyncRedditSubredditPosts",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
    "SORT_VALUES",
    "TIMEFRAME_VALUES",
]
