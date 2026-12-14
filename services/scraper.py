from bs4 import BeautifulSoup
from urllib.parse import quote
import feedparser
import json
import re
import requests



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

class FinvizScraper:

    def __init__(self) -> None:
        pass

    def get(self, signal: str = "topgainers", limit: int = 10):
        url = f"https://finviz.com/screener/stocks.ashx?v=111&s=ta_{signal}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    
        res = requests.get(url, headers=headers, timeout=10)
        if res.status_code != 200:
            return []
        # with open("test.txt", "w") as f:
        #     f.write(res.text)
        soup = BeautifulSoup(res.text, "html.parser")
        text = str(soup.find_all("script"))
        # text = str(soup)
        match = re.search(r'\{"text"[^\]]+\}\}', text)
        if not match:
            return []
    
        stocks = json.loads(f"[{match.group(0)}]")
        results = []
    
        for item in stocks[:limit]:
            text = item.get("text", {})
            nums = item.get("numbers", {})
            price = nums.get("price")
            change = nums.get("change")
            volume = nums.get("volume")
    
            results.append({
                "ticker": text.get("ticker"),
                "company": text.get("company"),
                "price": round(price, 2) if price is not None else None,
                "change": f"{change:.2f}%" if change is not None else None,
                "volume": volume if volume is not None else None
            })
    
        return results


if __name__ == "__main__":
    f = FinvizScraper()
    print(f.get())