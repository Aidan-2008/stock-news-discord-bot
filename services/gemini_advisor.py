import os
import dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError


class APINotFound(Exception):
    pass

class SystemPromptFileEmpty(Exception):
    pass

dotenv.load_dotenv()
class GeminiStockAdvisor:
    def __init__(self, model: str = "gemini-3.8-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise APINotFound
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def load_system_prompt(self, filename: str, base_prompt = "Base on these meterial, Please give the advisor suggestions.") -> str:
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



if __name__ == "__main__":
    gemini = GeminiStockAdvisor()
    print(gemini.load_system_prompt("system_prompt.txt"))