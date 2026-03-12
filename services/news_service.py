import yfinance as yf
from textblob import TextBlob


def fetch_news(ticker: str, limit: int = 5) -> list:
    """
    Fetch latest news headlines for a ticker using yfinance.
    """

    stock = yf.Ticker(ticker)
    news_items = stock.news

    headlines = []

    if news_items:
        for item in news_items[:limit]:

            title = None

            if isinstance(item, dict):
                title = item.get("title")

                if not title and "content" in item:
                    title = item["content"].get("title")

            if title:
                headlines.append(title)

    return headlines


def analyze_sentiment(headlines: list) -> float:
    """
    Analyze sentiment of news headlines.
    Returns average polarity score (-1 to +1).
    """

    if not headlines:
        return 0.0

    scores = []

    for headline in headlines:
        blob = TextBlob(headline)
        scores.append(blob.sentiment.polarity)

    avg_score = sum(scores) / len(scores)

    return float(round(avg_score, 4))