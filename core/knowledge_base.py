from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from datetime import datetime


@dataclass
class PaperRecord:
    paper_id: str
    title: str
    authors: List[str]
    source: str
    year: int
    abstract: str = ""
    keywords: List[str] = field(default_factory=list)
    structured_info: Dict[str, Any] = field(default_factory=dict)
    scores: Dict[str, float] = field(default_factory=dict)
    citations: int = 0


class KnowledgeBase:
    def __init__(self):
        self._papers: Dict[str, PaperRecord] = {}
        self._search_history: List[Dict] = []
        self._gap_analysis: Dict[str, Any] = {}
        self._method_candidates: List[Dict] = []
        self._manuscript_drafts: List[str] = []
        self._critique_history: List[Dict] = []
        self._token_usage: int = 0

    def add_paper(self, paper: PaperRecord):
        self._papers[paper.paper_id] = paper

    def add_papers(self, papers: List[PaperRecord]):
        for p in papers:
            self._papers[p.paper_id] = p

    def get_paper(self, paper_id: str) -> Optional[PaperRecord]:
        return self._papers.get(paper_id)

    def get_all_papers(self) -> List[PaperRecord]:
        return list(self._papers.values())

    def count(self) -> int:
        return len(self._papers)

    def log_search(self, query: str, source: str, results: int):
        self._search_history.append({
            "query": query,
            "source": source,
            "results": results,
            "timestamp": datetime.now().isoformat(),
        })

    def set_gap_analysis(self, analysis: Dict):
        self._gap_analysis = analysis

    def get_gap_analysis(self) -> Dict:
        return self._gap_analysis

    def add_method_candidate(self, candidate: Dict):
        self._method_candidates.append(candidate)

    def add_manuscript_draft(self, draft: str):
        self._manuscript_drafts.append(draft)

    def add_critique(self, critic: Dict):
        self._critique_history.append(critic)

    def add_tokens(self, tokens: int):
        self._token_usage += tokens

    def get_token_usage(self) -> int:
        return self._token_usage

    def summary(self) -> Dict:
        return {
            "papers_collected": self.count(),
            "search_queries": len(self._search_history),
            "gaps_identified": len(self._gap_analysis.get("gaps", [])),
            "method_candidates": len(self._method_candidates),
            "revision_rounds": len(self._manuscript_drafts),
            "critique_entries": len(self._critique_history),
            "total_tokens": self._token_usage,
        }
