import time
import random
import threading
from typing import Dict, List

from core.knowledge_base import KnowledgeBase, PaperRecord
from core.llm import LLMInterface, DEMO_RESPONSES
from config import OrchestrationConfig


class DeepReadAgent:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config

    def process_paper(self, paper: PaperRecord) -> Dict:
        fields = {
            "problem_statement": f"Problem identified: {paper.title[:40]}...",
            "methodology": f"Method: deep learning based approach",
            "dataset": f"Dataset: MEMS device characterization data",
            "limitations": f"Limitation: generalization to new topologies",
            "key_results": f"Result: R² > 0.92 on test set",
            "future_work": f"Future: multi-physics coupling extension",
        }
        paper.structured_info = fields
        time.sleep(random.uniform(0.1, 0.3))
        self.kb.add_tokens(random.randint(2000, 5000))
        return fields


class DeepReadPool:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config
        self.agent = DeepReadAgent(kb, llm, config)

    def process(self, papers: List[PaperRecord]):
        pool_size = self.config.deep_read.pool_size
        chunk_size = max(1, len(papers) // pool_size)
        chunks = [papers[i:i + chunk_size] for i in range(0, len(papers), chunk_size)]

        for chunk in chunks:
            for paper in chunk:
                self.agent.process_paper(paper)

        time.sleep(random.uniform(0.5, 1.0))
