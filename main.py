from services.stock_api import Stock
from services.news_scraper import NewsScraper
from services.gemini_advisor import GeminiStockAdvisor as GSA

if __name__ == "__main__":
    stock_code = input("Which stock would you like to search: ")
    gsa = GSA(Stock=Stock, NewsScraper=NewsScraper, code=stock_code)
    prompt = gsa.build_prompt()
    gsa.write(gsa.request_with_retry(prompt=prompt))