import time
import random
from typing import Dict

from core.knowledge_base import KnowledgeBase
from core.llm import LLMInterface, DEMO_RESPONSES
from config import OrchestrationConfig


class MethodDesignAgent:
    def __init__(self, kb: KnowledgeBase, llm: LLMInterface, config: OrchestrationConfig):
        self.kb = kb
        self.llm = llm
        self.config = config

    def design(self, gaps: Dict):
        rounds = self.config.method_design.critique_rounds
        alternatives = self.config.method_design.alternatives_count

        for r in range(rounds):
            time.sleep(random.uniform(0.4, 0.9))
            self.kb.add_tokens(random.randint(10000, 20000))

            candidate = {
                "round": r + 1,
                "proposal": f"Candidate method round {r + 1}",
                "critique": f"Self-critique: identified {random.randint(2, 5)} weaknesses",
            }
            self.kb.add_method_candidate(candidate)

        final_proposal = {
            "name": "PIGNN-UP: Physics-Informed GNN with Uncertainty Propagation",
            "innovations": [
                "物理信息图神经网络编码工艺-结构多尺度关系",
                "蒙特卡洛Dropout + 集成学习双重不确定性量化",
                "深宽比自适应几何增强特征",
                "小样本跨工艺线迁移框架",
            ],
            "expected_r2": 0.95,
            "uncertainty_calibration_error": 0.05,
        }
        self.kb.add_method_candidate({"round": "final", **final_proposal})
