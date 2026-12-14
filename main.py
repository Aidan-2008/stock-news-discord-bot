from services.stock_api import Stock
from services.scraper import NewsScraper, FinvizScraper
from services.gemini_advisor import GeminiStockAdvisor as GSA

def advise(stock: str = ""):
    stock_code = stock if stock else input("Which stock would you like to search: ")
    gsa = GSA(Stock=Stock, NewsScraper=NewsScraper, code=stock_code)
    prompt = gsa.build_prompt()
    response = gsa.request_with_retry(prompt=prompt) 
    gsa.write(response)
    return response

def top(signal: str = "topgainers", limit: int = 10):
    
    limit = max(limit, 1)
    limit = min(limit, 20)
        
    finviz = FinvizScraper()
    data = finviz.get(signal=signal, limit=limit)
    if data == []:
        return "Not found."
    # response = [
    #     f"{"Ticker":<7}{"Company":<40}{"price":>6}{"change":>9}{"volume":>11}",
    # ]
    # for each in data:
    #     response.append(f"{each["ticker"]:<7}{each["company"][:39]:<40}{each["price"]:>6}{each["change"]:>9}{each["volume"]:>11}")
    response = [
        f"| {"Ticker"} | {"Company"} | {"Price"} | {"Change"} | {"Volume"} |",
        f"| :--- | :--- | ---: | ---: | ---: |"
    ]
    for each in data:
        response.append(f"| {each["ticker"]} | {each["company"]} | {each["price"]} | {each["change"]} | {each["volume"]} |")

    return "\n".join(response)
    

if __name__ == "__main__":
    print(top())