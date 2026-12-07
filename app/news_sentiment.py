import feedparser

rss_url = (
    "https://feeds.finance.yahoo.com/rss/2.0/headline?s=RELIANCE.NS&region=US&lang=en-US"
)

feed = feedparser.parse(rss_url)

print("Entries:", len(feed.entries))

print(feed.entries)