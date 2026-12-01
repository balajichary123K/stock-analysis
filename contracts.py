# contracts.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class RetrievedChunk:
    text: str
    source_pdf: str
    page: int
    section: str
    relevance_score: float

@dataclass
class StockData:
    current_price: float
    market_cap: str
    pe_ratio: float
    high_52w: float
    low_52w: float

@dataclass
class NewsItem:
    title: str
    url: str
    source: str
    date: str

@dataclass
class AnalysisResult:
    answer: str
    citations: list
    stock_data: Optional[StockData]
    news: list
    confidence: float

# === FUNCTION SIGNATURES (each person implements their own) ===

# Person A implements this:
def retrieve(query: str, company: str, top_k: int = 5) -> list[RetrievedChunk]:
    raise NotImplementedError

# Person B implements this:
def analyze(question: str, company: str) -> AnalysisResult:
    raise NotImplementedError

# Person C calls analyze() in their UI   