import json
import feedparser

RSS_FEEDS = [
    "https://nitter.net/geoffreyhinton/rss",
    "https://nitter.net/karpathy/rss",
    "https://nitter.net/Yoshua_Bengio/rss",
    "https://nitter.net/elonmusk/rss",
    "https://nitter.net/sama/rss",
    "https://nitter.net/AndrewYNg/rss",
    "https://nitter.net/jensenhuang/rss",
    "https://nitter.net/paulg/rss",
    "https://nitter.net/ylecun/rss",
    "https://nitter.net/gdb/rss",
    "https://nitter.net/demishassabis/rss",
    "https://nitter.net/soumithchintala/rss"
]
OUTPUT_FILE = "feed.json"


def fetch_feed(url: str):
    feed = feedparser.parse(url)
    return feed


def main():
    all_feeds = []
    for url in RSS_FEEDS:
        feed = fetch_feed(url)
        data = {
            "title": feed.feed.get("title", ""),
            "url": url,
            "entries": [
                {
                    "title": entry.get("title", ""),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                }
                for entry in feed.entries
            ],
        }
        all_feeds.append(data)
        print(f"{data['title']}: {len(data['entries'])} entries")
    with open(OUTPUT_FILE, "w") as f:
        json.dump(all_feeds, f, indent=2)
    print(f"Wrote {sum(len(f['entries']) for f in all_feeds)} total entries to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
