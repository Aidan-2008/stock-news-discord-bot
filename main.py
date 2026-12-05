from services.stock_api import Stock
from services.news_scraper import NewsScraper
from services.gemini_advisor import GeminiStockAdvisor as GSA

def main(stock: str = ""):
    stock_code = stock if stock else input("Which stock would you like to search: ")
    gsa = GSA(Stock=Stock, NewsScraper=NewsScraper, code=stock_code)
    prompt = gsa.build_prompt()
    response = gsa.request_with_retry(prompt=prompt) 
    gsa.write(response)
    return response

if __name__ == "__main__":
    main()