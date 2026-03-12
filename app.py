import streamlit as st
import pandas as pd
from graph.builder import build_graph

st.set_page_config(page_title="AI ESG Intelligence", layout="wide")

st.title("AI ESG Intelligence Dashboard")
st.write("Analyze ESG performance of companies using AI.")

graph = build_graph()

mode = st.radio(
    "Select Analysis Type",
    ["Single Company ESG", "Compare Companies"]
)

available_companies = [
    "TSLA", "NVDA", "AAPL", "MSFT", "GOOGL", "AMZN"
]


def run_analysis(ticker):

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




if mode == "Single Company ESG":

    ticker = st.selectbox(
        "Choose a company",
        available_companies
    )

    if st.button("Run ESG Analysis"):

        result = run_analysis(ticker)

        esg = result["esg_scores"]

        st.subheader(f" ESG Analysis for {ticker}")

        col1, col2, col3 = st.columns(3)

        col1.metric("Environmental", esg["environmental"])
        col2.metric("Social", esg["social"])
        col3.metric("Governance", esg["governance"])

        st.metric("Overall ESG Score", result["overall_esg"])

        st.write("**Explanation:**")
        st.write(esg["explanation"])




if mode == "Compare Companies":

    tickers = st.multiselect(
        "Choose companies to compare",
        available_companies,
        default=["TSLA", "NVDA", "AAPL"]
    )

    if st.button("Run Comparison"):

        results = []

        progress = st.progress(0)

        for i, ticker in enumerate(tickers):

            result = run_analysis(ticker)

            esg = result["esg_scores"]

            results.append({
                "Ticker": ticker,
                "Environmental": esg["environmental"],
                "Social": esg["social"],
                "Governance": esg["governance"],
                "Overall ESG": result["overall_esg"]
            })

            progress.progress((i + 1) / len(tickers))

        df = pd.DataFrame(results)

        st.subheader("📈 ESG Comparison")

        st.dataframe(df)

        st.bar_chart(df.set_index("Ticker")["Overall ESG"])

        best = df.loc[df["Overall ESG"].idxmax()]

        st.success(
            f"🏆 Best ESG Company: {best['Ticker']} "
            f"(Score: {best['Overall ESG']})"
        )