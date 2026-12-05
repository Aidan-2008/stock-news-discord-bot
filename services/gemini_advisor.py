import os
from time import sleep
import dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError



class APINotFound(Exception):
    pass

class SystemPromptFileEmpty(Exception):
    pass

class GeneratedResponseError(Exception):
    pass

dotenv.load_dotenv()
class GeminiStockAdvisor:
    def __init__(self, Stock, NewsScraper, model: str = "gemini-3.8-flash", code="AAPL"):
        
        self.stock = Stock()
        self.news = NewsScraper()
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise APINotFound
        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.code = code

    def _load_system_prompt(self, filename: str, base_prompt = "Base on these meterial, Please give the advisor suggestions.") -> str:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, filename)
        if os.path.exists(file_path):
            try:
                with open(file_path, mode="r", encoding="utf-8") as f:
                    system_prompt = f.read().strip()
                    if system_prompt:
                        return system_prompt
                    raise SystemPromptFileEmpty
            except SystemPromptFileEmpty:
                print("System Prompt file not found.")
                return base_prompt
            except Exception as e:
                print(f"An error occur: <{e}>")
                return base_prompt
        print(f"File Not Found: <{filename}>")
        return base_prompt

    def _build_stock_prompt(self, code: str):
        self.stock.set_ticker(code)
        self.stock_info = self.stock.build_stock_info()
        if self.stock_info != None:
            prompt = [
                f"The following is the latest stock information for {self.stock_info["stock name"]}({self.stock_info["code"]}):",
                f"Start Price: {self.stock_info.get("start", "N/A"):.2f}, Latest price: {self.stock_info.get("end", "N/A"):.2f}, Growth Ratio: {self.stock_info.get("change", "N/A"):.2f}",
                f"Range High: {self.stock_info.get("high", "N/A"):.2f} and Low: {self.stock_info.get("low", "N/A"):.2f}",
                f"Latest Volume: {self.stock_info.get("last_vol", "N/A"):.2f}, Average Volume: {self.stock_info.get("avg_vol", "N/A"):.2f}, Volume Ratio: {self.stock_info.get("vol_ratio", "N/A"):.2f}",
                f"Date: {self.stock_info.get("start date", "N/A")} - {self.stock_info.get("end date", "N/A")}"
            ]
            return "\n".join(prompt)
        return ""

    def _build_news_prompt(self, limit = 5):
        stock_name = self.stock_info["stock name"] if self.stock_info != None else ""
        if stock_name:
            news = self.news.fetch_news_rss(f"{stock_name} stock", limit=limit)
            news_prompt = self.news.format_news_for_ai(f"{stock_name} stock", news)
            return news_prompt
        return ""

    def build_prompt(self):
        self.prompt = ""
        system_prompt = self._load_system_prompt("system_prompt.txt")
        stock_prompt = self._build_stock_prompt(self.code)
        news_prompt = self._build_news_prompt()
        return system_prompt + "\n\n" + stock_prompt + "\n\n" + news_prompt if stock_prompt != "" else ""
    
    def _single_request(self, prompt: str) -> str | bool:
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.3,
                    max_output_tokens=3000,
                ),
            )
            if response.text:  
                return response.text
            raise GeneratedResponseError
        
        except APIError as e:
            print(f"Gemini API Error: <{e}>")
            return False
        except GeneratedResponseError:
            print("Generated Response Error.")
            return False
        except Exception as e:
            print(f"An error occur: <{e}>")
            return False

    def request_with_retry(self, prompt: str, retries: int = 0, max_retry: int = 3) -> str:
        if prompt == "":
            return "Cannot find Corresponding stock"
        if retries >= max_retry:
            print("Failed to generate.")
            return "Failed to generate"
        sleep(2**retries - 1)
        print(f"Try get answer. Attemp {retries+1}")
        response = self._single_request(prompt=prompt)
        if response:
            return response
        return self.request_with_retry(prompt=prompt, retries=retries+1)

    def write(self, text, filename: str = "output.md"):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, filename)
        # if not os.path.exists(file_path):
        #     os.mkdir(file_path)
        with open(file_path, mode="w", encoding="utf-8") as file:
            file.write(text)
        print("File writed.")

if __name__ == "__main__":
    gemini = GeminiStockAdvisor()
    prompt = gemini.build_prompt()
    # print(prompt)

    gemini.write(gemini.request_with_retry(prompt=prompt))