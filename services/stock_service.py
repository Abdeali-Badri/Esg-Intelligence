import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker: str) -> dict:
    """
    Fetch 5-year stock data and compute key financial metrics.
    """

    stock = yf.Ticker(ticker)

    info = stock.info
    history = stock.history(period="5y")

    # Default values
    five_year_return = 0
    annualized_volatility = 0

    if not history.empty:
        try:
            start_price = history["Close"].iloc[0]
            end_price = history["Close"].iloc[-1]

            # Total Return %
            five_year_return = ((end_price - start_price) / start_price) * 100

            # Volatility (Standard Deviation of daily returns * sqrt(252))
            daily_returns = history["Close"].pct_change().dropna()
            annualized_volatility = daily_returns.std() * (252 ** 0.5)

        except Exception:
            pass

    return {
        "ticker": ticker,
        "current_price": float(info.get("currentPrice", 0)),
        "market_cap": float(info.get("marketCap", 0)),
        "sector": info.get("sector"),
        "pe_ratio": float(info.get("trailingPE", 0)),
        "five_year_return": float(round(five_year_return, 2)),
        "annualized_volatility": float(round(annualized_volatility, 4)),
    }