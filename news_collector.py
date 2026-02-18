import feedparser

rss_urls = [
    "https://www.hankyung.com/feed/finance",
    "https://www.hankyung.com/feed/international",
]

def collect_news():
    articles = []
    for url in rss_urls:
        feed = feedparser.parse(url)
        for entry in feed.entries[:5]:
            articles.append({
                "title": entry.title,
                "link": entry.link,
            })
    return articles

if __name__ == "__main__":
    news = collect_news()
    for n in news:
        print(n["title"])
        print(n["link"])
        print("-" * 40)
