import yfinance as yf

class StockNameError(Exception):
    pass
class GetStockHistoryError(Exception):
    pass

class Stock:
    def __init__(self) -> None:
        self.stock = None
        self.history = None

    def _is_ticker_valid(self, stock_code: str) -> bool:
        code = stock_code.strip().upper()
        if code == "":
            return False
        try:
            df = yf.Lookup(code).get_all()
            return not df.empty and code in df.index.str.upper()
        except Exception as e:
            print(f"An error occur: <{e}>")
            return False
            
    def set_ticker(self, stock_code: str, period="10d", interval="1d"):
        self.code = stock_code.strip().upper()
        try:
            if not self._is_ticker_valid(self.code):
                raise StockNameError
            self.stock = yf.Ticker(self.code)
            info = self.stock.info or {}
            self.name = info.get("longName") or info.get("shortName") or self.code
            self.history = self.stock.history(period=period, interval=interval).drop(columns=["Dividends", "Stock Splits"]).dropna(subset=["Close"])[-5:]
        except StockNameError:
            print("Stock Not Found.")
        except Exception as e:
            print(f"An error occur: <{e}>")

    def build_stock_info(self) -> dict | None:
        
        def _format_date(idx_val) -> str:
            if hasattr(idx_val, "strftime"):
                return idx_val.strftime("%Y-%m-%d")
            return str(idx_val)[:10]
            
        try:
            if self.history is None:
                raise GetStockHistoryError
            start_close = float(self.history["Close"].iloc[0])
            end_close = float(self.history["Close"].iloc[-1])
            period_high = self.history["High"].max()
            period_low = self.history["Low"].min()
            change = ((end_close - start_close) / start_close * 100) if start_close else 0.0

            avg_vol = self.history["Volume"].mean() if "Volume" in self.history else 0.0
            last_vol = self.history["Volume"].iloc[-1] if "Volume" in self.history else 0.0
            vol_ratio = (last_vol/avg_vol) if avg_vol else 0.0
            start_date = _format_date(self.history.index[0])
            end_date = _format_date(self.history.index[-1])

            print("Get stock info.")
            return {"stock name": self.name,
                    "code": self.code,
                    "start": start_close,
                    "end": end_close,
                    "change": change,
                    "high": period_high,
                    "low": period_low,
                    "last_vol": last_vol,
                    "avg_vol": avg_vol,
                    "vol_ratio": vol_ratio,
                    "start date": start_date,
                    "end date": end_date}
        except GetStockHistoryError:
            print("Get Stock History Failed.")
            return None
            
        

if __name__ == "__main__":
    stock = Stock()
    stock.set_ticker("KO")
    print(stock.history)
    print(stock.build_stock_info())
    # print(stock.name)
    # print(stock.history)