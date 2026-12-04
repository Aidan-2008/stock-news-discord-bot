# stock-news-discord-bot
An LLM powered Discord bot that acts as a stock advisor, which help users think through what to do next with a stock.


> ## **Disclaimer**
>This project is for **Informational** and **Eduactional** purposes only. Please always do your own research before making any investment decision.

---

### Why make this project

Why I make this project is because my science project in high school is using only stock information (open, close, high, low, volume) to train a model to predict the future stock price, but the result didn't match my expection.

And now I have this chance to challenge again, then I decide to do this project with another method.

### Usage
- Help making decisions with stock.

### Features
- **Stock price**: Use [yfinance](https://github.com/ranaroussi/yfinance) to get stock informations.
- **News**: Use news.google.com/rss to scrap news about the company.
- **LLMs**: Giving this two information to LLMs ([Gemini-3.8-flash](https://aistudio.google.com/docs/models/gemini-3.8-flash)) to generate the investment recommendation.

### Project Structure
```text
stock-news-discord-bot/
|-services/
| |-gemini_advisor.py
| |-news_scraper.py
| --stock_api.py
|-main.py
--system_prompt.txt
```

### Todo
- [x] Get stock informations
- [x] Get stock news
- [x] Connect with Gemini API
- [x] Add README.md
- [ ] Connect to Discord bot


< Last change time: 2026/12/4 >