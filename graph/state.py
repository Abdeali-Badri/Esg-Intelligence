from typing import TypedDict, Dict, List


class ESGState(TypedDict):
    ticker: str
    stock_data: Dict
    news: List[str]
    sentiment: float
    esg_scores: Dict
    overall_esg: float