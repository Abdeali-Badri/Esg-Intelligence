import json
import os

from services.stock_service import fetch_stock_data
from services.news_service import fetch_news, analyze_sentiment
from services.llm_service import generate_esg_scores


MEMORY_FILE = "memory/esg_history.json"


def stock_node(state):
    ticker = state["ticker"]

    state["stock_data"] = fetch_stock_data(ticker)

    return state


def news_node(state):
    ticker = state["ticker"]

    state["news"] = fetch_news(ticker)

    return state


def sentiment_node(state):

    state["sentiment"] = analyze_sentiment(state["news"])

    return state


def esg_node(state):

    state["esg_scores"] = generate_esg_scores(
        state["stock_data"],
        state["news"],
        state["sentiment"]
    )

    return state


def weighted_esg_node(state):

    esg = state["esg_scores"]

    e = esg.get("environmental", 0)
    s = esg.get("social", 0)
    g = esg.get("governance", 0)

    overall = (0.4 * e) + (0.3 * s) + (0.3 * g)

    state["overall_esg"] = round(overall, 2)

    return state


def memory_node(state):

    ticker = state["ticker"]
    score = state["overall_esg"]

    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump({}, f)

    with open(MEMORY_FILE, "r") as f:
        data = json.load(f)

    if ticker not in data:
        data[ticker] = []

    data[ticker].append(score)

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

    return state