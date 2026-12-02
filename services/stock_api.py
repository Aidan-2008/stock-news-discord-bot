import yfinance as yf

class StockNameError(Exception):
    pass

class Stock:
    def __init__(self) -> None:
        self.stock = None
        self.history = []

    def is_ticker_valid(self, stock_code: str) -> bool:
        code = stock_code.strip().upper()
        if code == "":
            return False
        try:
            df = yf.Lookup(code).get_all()
            return not df.empty and code in df.index.str.upper()
        except Exception as e:
            print(f"An error occur: <{e}>")
            return False
            
    def set_ticker(self, stock_code: str, period="5d", interval="1h"):
        code = stock_code.strip().upper()
        try:
            if not self.is_ticker_valid(code):
                raise StockNameError
            self.stock = yf.Ticker(stock_code)
            info = self.stock.info or {}
            self.name = info.get("longName") or info.get("shortName") or code
            self.history = self.stock.history(period=period, interval=interval)
            self.history = self.history.drop(columns=["Dividends", "Stock Splits"])
        except StockNameError:
            print("Stock Not Found.")
        except Exception as e:
            print(f"An error occur: <{e}>")


def main():
    stock = Stock()
    stock.set_ticker("KO")
    print(stock.name)
    print(stock.history)

if __name__ == "__main__":
    main()