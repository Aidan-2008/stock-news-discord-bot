from services.gemini_advisor import GeminiStockAdvisor as GSA

if __name__ == "__main__":
    gsa = GSA()
    prompt = gsa.build_prompt()
    gsa.write(gsa.request_with_retry(prompt=prompt))