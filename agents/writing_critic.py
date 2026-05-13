import time
import random
from typing import Dict, List

from core.knowledge_base import KnowledgeBase
from core.llm import LLMInterface, DEMO_RESPONSES
from config import OrchestrationConfig


class WritingAgent:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config

    def draft(self) -> str:
        time.sleep(random.uniform(0.3, 0.6))
        self.kb.add_tokens(random.randint(15000, 25000))
        draft = f"[Manuscript Draft] Content generated ({random.randint(3500, 5500)} words)"
        self.kb.add_manuscript_draft(draft)
        return draft

    def revise(self, critiques: List[Dict]) -> str:
        time.sleep(random.uniform(0.3, 0.6))
        self.kb.add_tokens(random.randint(10000, 20000))
        draft = f"[Manuscript Revision] Revised based on {len(critiques)} critiques"
        self.kb.add_manuscript_draft(draft)
        return draft


class CriticAgent:
    def __init__(self, role: str, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.role = role
        self.kb = kb
        self.llm = llm
        self.config = config

    def critique(self, draft: str) -> Dict:
        time.sleep(random.uniform(0.2, 0.4))
        self.kb.add_tokens(random.randint(3000, 7000))
        passed = random.random() > 0.35
        result = {
            "role": self.role,
            "passed": passed,
            "comments": f"[{self.role}] {'Approved' if passed else 'Needs revision: specific issues found'}",
        }
        self.kb.add_critique(result)
        return result


class WritingCriticLoop:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config
        self.writer = WritingAgent(kb, llm, config)
        self.critics = [
            CriticAgent("method", kb, llm, config),
            CriticAgent("experiment", kb, llm, config),
            CriticAgent("writing", kb, llm, config),
        ]

    def run(self):
        max_rounds = self.config.writing_critic.revision_rounds

        draft = self.writer.draft()

        for r in range(max_rounds):
            critiques = [c.critique(draft) for c in self.critics]
            all_passed = all(c["passed"] for c in critiques)

            if all_passed:
                break

            draft = self.writer.revise(critiques)
            time.sleep(random.uniform(0.3, 0.6))
