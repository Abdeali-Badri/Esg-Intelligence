from graph.builder import build_graph


def run_analysis(ticker):

    graph = build_graph()

    initial_state = {
        "ticker": ticker,
        "stock_data": {},
        "news": [],
        "sentiment": 0.0,
        "esg_scores": {},
        "overall_esg": 0.0
    }

    result = graph.invoke(initial_state)

    return result


def main():

    tickers = ["TSLA", "NVDA", "AAPL","MSFT", "GOOGL"]

    results = []

    for t in tickers:

        print("\nRunning ESG analysis for:", t)

        result = run_analysis(t)

        results.append({
            "ticker": t,
            "score": result["overall_esg"]
        })

    print("\n  ESG COMPARISON \n")

    for r in results:
        print(r["ticker"], ":", r["score"])

    print("\nBest ESG Company:")

    best = max(results, key=lambda x: x["score"])

    print(best["ticker"], "with score", best["score"])


if __name__ == "__main__":
    main()