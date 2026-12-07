# stock-news-discord-bot
An LLM-powered Discord bot that helps users analyze stocks by combining financial data and company-related news, providing insights to support their investment decisions.


> ## **Disclaimer**
>This project is for **informational** and **educational** purposes only. Please always do your own research before making any investment decision.

---

### Why make this project

My previous science project in high school is training a machine learning model based on the stock's open, close, high, low and volume (OHLCV), but the result didn't match my expectations.

With this project, I want to solve the problem from another perspective. Instead of using only historical data to predict future price, I decide to use LLMs to provide the stock analysis, and see if LLMs can get a better result or not.

### Usage
- Help users analyze stocks and think through potential investment decisions.

### Features
- **Stock Data**: Retrieve stock information using [yfinance](https://github.com/ranaroussi/yfinance).
- **News Retrieval**: Collect company-related news using Google News RSS feeds.
- **LLM Analysis**: Combine stock data and relevant news to generate investment insights using LLMs ([Gemini-3.8-flash](https://aistudio.google.com/docs/models/gemini-3.8-flash)).
- **Ranking**: Rank stocks from Finviz.

### Command
- **/stock** (Stock Price and News Inquiry with AI Analysis)
  - ticker (Enter a stock ticker, such as AAPL, NVDA)
- **/top** (Get top stocks from Finviz)
  - signal (Signal name, e.g. topgainers, toplosers, mostactive)
  - limit (Maximum size, more than 1 and less than 20)

### Project Structure
```text
stock-news-discord-bot/
|-services/
| |-gemini_advisor.py
| |-news_scraper.py
| --stock_api.py
|-main.py
|-bot.py
--system_prompt.txt
```

### Todo
- [x] Get stock informations
- [x] Get stock news
- [x] Connect with Gemini API
- [x] Add README.md
- [x] Connect to Discord bot
- [x] Add Top command 


< Last change time: 2026/12/7 >