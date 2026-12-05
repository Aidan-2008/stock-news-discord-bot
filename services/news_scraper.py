from urllib.parse import quote
import feedparser

class NewsScraper:
    def __init__(self) -> None:
        pass
        
    def fetch_news_rss(self, query: str, limit: int = 10) -> list[dict]:
        encoded_query = quote(query.strip())
        rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-US&gl=US&ceid=US:en"
    
        feed = feedparser.parse(rss_url)
        articles = []
    
        for entry in feed.entries[:limit]:
            source = ""
            if hasattr(entry, "source") and isinstance(entry.source, dict):
                source = entry.source.get("title", "")
    
            articles.append({
                "title": entry.get("title", "").strip(),
                "published": entry.get("published", ""),
                "source": source,
                "link": entry.get("link", ""),
            })
        print("Get stock news.")
        return articles


    def format_news_for_ai(self, symbol: str, articles: list[dict]) -> str:
        if not articles:
            return f"Cannot find recent news about {symbol}"
    
        lines = [f"Below is recent news regarding {symbol}. Please assess the market sentiment, key events, and potential impact:"]
        for idx, item in enumerate(articles, start=1):
            src = f" [{item['source']}]" if item["source"] else ""
            pub = f" ({item['published']})" if item["published"] else ""
            lines.append(f"{idx}. {item['title']}{src}{pub}")
        return "\n".join(lines)


# if __name__ == "__main__":
#     news = fetch_news_rss("NVDA stock", limit=5)
#     prompt_text = format_news_for_ai("NVDA stock", news)
#     print(prompt_text)