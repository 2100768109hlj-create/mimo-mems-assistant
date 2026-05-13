import time
import random
from typing import List

from core.knowledge_base import KnowledgeBase, PaperRecord
from core.llm import LLMInterface, DEMO_RESPONSES
from config import OrchestrationConfig


class SearchAgent:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config

    def search(self, topic: str) -> List[PaperRecord]:
        sources = self.config.search.sources
        rounds = self.config.search.keyword_refinement_rounds
        all_papers = []

        for round_idx in range(rounds):
            for source in sources:
                result_count = random.randint(35, 65)
                self.kb.log_search(f"{topic} (round {round_idx + 1})", source, result_count)
                self.kb.add_tokens(random.randint(4000, 8000))

                papers = self._generate_mock_papers(source, result_count // len(sources))
                all_papers.extend(papers)

            time.sleep(random.uniform(0.3, 0.6))

        self.kb.add_papers(all_papers)
        return all_papers

    def _generate_mock_papers(self, source: str, count: int) -> List[PaperRecord]:
        titles = [
            "Physics-Informed Neural Networks for MEMS Resonator Frequency Prediction",
            "DeepONet-based Surrogate Modeling of Microresonator Dynamics",
            "Graph Neural Networks for MEMS Process-Structure-Property Mapping",
            "Transfer Learning for MEMS Accelerometer Calibration",
            "Reinforcement Learning for MEMS Inverse Design Optimization",
            "Bayesian Optimization of MEMS Fabrication Parameters",
            "Multi-fidelity Surrogate Models for MEMS Finite Element Analysis",
            "Data-driven Discovery of MEMS Material Properties",
            "PINN-driven Accelerometer Design Space Exploration",
            "Uncertainty Quantification in MEMS Deep Learning Surrogates",
            "Foundation Model for Microsystems Design Automation",
            "Contrastive Learning for MEMS Device Representation",
            "Transformer-based MEMS Process Optimization",
            "Diffusion Models for MEMS Geometry Generation",
            "Self-supervised Learning for MEMS Fabrication Defect Detection",
        ]
        papers = []
        for i in range(min(count, len(titles))):
            papers.append(PaperRecord(
                paper_id=f"{source}_{i:04d}",
                title=titles[i],
                authors=[f"Author {chr(65 + j)}" for j in range(random.randint(2, 6))],
                source=source,
                year=random.choice([2023, 2024, 2025]),
                keywords=["MEMS", "deep learning", "surrogate model"],
                citations=random.randint(5, 200),
            ))
        return papers
