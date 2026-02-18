import feedparser
from datetime import datetime

rss_urls = [
    "https://www.hankyung.com/feed/finance",
    "https://www.hankyung.com/feed/international",
]

articles = []

for url in rss_urls:
    feed = feedparser.parse(url)
    for entry in feed.entries[:6]:
        title = entry.get("title", "")
        summary = entry.get("summary", "")
        link = entry.get("link", "")
        if title:
            articles.append((title, summary, link))

articles = articles[:10]

news_text = ""
for i, (t, s, l) in enumerate(articles, 1):
    news_text += f"{i}. 제목: {t}\n   요약: {s}\n   링크: {l}\n\n"

today = datetime.now().strftime("%Y-%m-%d")

prompt = f"""너는 '하루 1장 경제 카드뉴스' 편집자다.
아래 뉴스 묶음을 읽고 카드뉴스 1장 원고를 작성해라.

형식:
[날짜] {today}
[헤드라인]
[오늘 핵심 3줄]
[숫자/지표 3개]
[시사점 2줄]
[오늘의 용어 1개]
[출처]

뉴스 묶음:
{news_text}
"""

filename = f"{today}_prompt.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write(prompt)

print(f"{filename} 생성 완료!")
