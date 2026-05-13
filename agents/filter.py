import time
import random
from typing import List

from core.knowledge_base import KnowledgeBase, PaperRecord
from core.llm import LLMInterface, DEMO_RESPONSES
from config import OrchestrationConfig


class FilterAgent:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config

    def filter(self, papers: List[PaperRecord]) -> List[PaperRecord]:
        dimensions = self.config.filter.dimensions
        top_k = self.config.filter.top_k

        scored = []
        for paper in papers:
            score = {
                dim: random.uniform(60, 98) for dim in dimensions
            }
            overall = sum(score.values()) / len(score)
            paper.scores = score
            scored.append((paper, overall))

        scored.sort(key=lambda x: x[1], reverse=True)
        top_papers = [p for p, _ in scored[:top_k]]
        self.kb.add_tokens(random.randint(12000, 20000))
        time.sleep(random.uniform(0.5, 1.0))
        return top_papers
