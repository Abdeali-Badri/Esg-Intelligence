from langgraph.graph import StateGraph, END
from graph.state import ESGState
from graph.nodes import (
    stock_node,
    news_node,
    sentiment_node,
    esg_node,
    weighted_esg_node,
    memory_node
)


def build_graph():

    builder = StateGraph(ESGState)

    builder.add_node("stock", stock_node)
    builder.add_node("news", news_node)
    builder.add_node("sentiment", sentiment_node)
    builder.add_node("esg", esg_node)
    builder.add_node("weighted", weighted_esg_node)
    builder.add_node("memory", memory_node)

    builder.set_entry_point("stock")

    builder.add_edge("stock", "news")
    builder.add_edge("news", "sentiment")
    builder.add_edge("sentiment", "esg")
    builder.add_edge("esg", "weighted")
    builder.add_edge("weighted", "memory")
    builder.add_edge("memory", END)

    return builder.compile()