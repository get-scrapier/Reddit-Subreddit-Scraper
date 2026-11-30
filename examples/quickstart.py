"""Reddit Subreddit Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_reddit_subreddit_posts import RedditSubredditPosts

client = RedditSubredditPosts()  # reads SCRAPIER_API_KEY

for post in client.iter_subreddit_posts("AbsoluteUnits",
                                        sort="top",
                                        timeframe="month",
                                        max_items=100):
    # downs is always 0 - use upvote_ratio
    print(post["score"], post["upvote_ratio"],
          post["num_comments"], post["title"][:50])
