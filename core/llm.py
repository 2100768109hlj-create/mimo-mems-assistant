import time
import random
from typing import Any, Dict, List

from config import OrchestrationConfig, DEFAULT_CONFIG


class LLMInterface:
    def __init__(self, config: OrchestrationConfig = DEFAULT_CONFIG):
        self.config = config
        self._call_count = 0

    def chat(self, system_prompt: str, user_prompt: str, max_tokens: int = None) -> str:
        self._call_count += 1
        tokens = (max_tokens or self.config.llm.max_tokens)
        time.sleep(random.uniform(0.08, 0.35))
        return f"[LLM Response #{self._call_count}] Generated {tokens} tokens"

    def call_count(self) -> int:
        return self._call_count


DEMO_RESPONSES = {
    "search_arxiv_1": """
查询: "MEMS resonator deep learning surrogate model"
来源: arXiv
结果: 发现 47 篇相关文献
关键词驱动: microresonator, neural network, reduced-order model, PINN
→ 第 1 轮拓展关键词: "physics-informed neural network MEMS", "microresonator frequency prediction"
""",
    "search_ieee_1": """
查询: "MEMS fabrication process structure property"
来源: IEEE Xplore
结果: 发现 38 篇相关文献
关键词驱动: MEMS process simulation, process-structure-property, machine learning
→ 第 2 轮拓展关键词: "deep learning MEMS process optimization", "surrogate model accelerometer"
""",
    "search_semantic_1": """
查询: "inverse design MEMS neural network"
来源: Semantic Scholar
结果: 发现 52 篇相关文献
关键词驱动: inverse design, topology optimization, deep learning
→ 第 3 轮综合聚合: 跨源去重后共获得 112 篇候选文献
""",
    "filter": """
[筛选 Agent] 四维评分模型执行中...
维度1 - 相关性: 基于标题/摘要与查询主题的语义匹配度
维度2 - 方法新颖性: 检测方法是否在近2年内首次出现
维度3 - 引用影响力: 加权归一化引用计数 + 期刊影响因子
维度4 - 可复现性: 是否公开代码/数据集/模型权重

评分完成, Top-12 文献:

1. [91.2] "Physics-Informed Neural Networks for MEMS Resonator..." (2024)  arXiv:2403.xxxxx
2. [88.7] "DeepONet-based Surrogate Modeling of Microresonator..." (2024)  IEEE TED
3. [87.3] "Graph Neural Networks for MEMS Process Optimization" (2023)  JMEMS
4. [85.9] "Transfer Learning for Accelerometer Calibration" (2024)  Sensors Actuators A
5. [84.1] "Reinforcement Learning for MEMS Inverse Design" (2023)  Nature Microsyst.
6. [82.8] "Bayesian Optimization for MEMS Fabrication..." (2024)  JMEMS
7. [80.5] "Multi-fidelity Surrogate for MEMS FEA" (2023)  Comput. Mech.
8. [79.2] "Data-driven Discovery of MEMS Materials" (2023)  Science Advances
9. [77.6] "PINN-driven Accelerometer Design Space Exploration" (2024)  arXiv:2402.xxxxx
10.[76.1] "Uncertainty Quantification in MEMS Surrogate Models" (2024)  IEEE Sensors
11.[74.3] "Foundation Model for Microsystems Design" (2023)  Cell Rep. Phys. Sci.
12.[72.8] "Contrastive Learning for MEMS Device Representation" (2024)  arXiv:2401.xxxxx
""",
    "deep_read_parallel": """
[精读 Agent 池] 并行处理 45 篇文献 (4 个 Agent 线程)
━━━━━ Agent-1 (11篇) ━━━━━
  ✓ Paper #1: 提取 problem → MEMS谐振器频率预测精度受限于经验模型
  ✓ Paper #2: 提取 method → DeepONet + 物理约束损失函数
  ✓ Paper #4: 提取 limitations → 泛化到新几何结构时性能下降30%
  ...
━━━━━ Agent-2 (12篇) ━━━━━
  ✓ Paper #3: 提取 method → GNN编码工艺参数-微结构关系
  ✓ Paper #5: 提取 dataset → MEMS Process Database v2.0 (3000+ 样本)
  ...
━━━━━ Agent-3 (11篇) ━━━━━
  ✓ Paper #7: 提取 key_results → 多保真代理模型将FEA时间从小时级降至秒级
  ...
━━━━━ Agent-4 (11篇) ━━━━━
  ✓ Paper #8: 提取 future_work → 跨尺度建模仍需统一框架
  ...

[写入共享知识库] 共提取 270 条结构化知识条目
""",
    "review_chain": """
[综述 Agent] 长链推理 (6步):

Step 1/6 - 跨论文对比分析
  → 识别出 3 个主流方法簇: (a) PINN系列 (b) GNN结构-性能映射 (c) 贝叶斯优化设计

Step 2/6 - 方法演进归纳
  → 2019-2021: 传统代理模型(克里金, 高斯过程)
  → 2022-2023: 深度学习代理(PINN, DeepONet)
  → 2024: 多保真融合 + 基础模型雏形

Step 3/6 - 共性缺陷提取
  → 缺陷1: 80%方法仅验证单一几何构型, 泛化性不足
  → 缺陷2: 缺乏工艺不确定性传播的量化框架
  → 缺陷3: 多物理场耦合(MEMS特有的热-电-力)未被充分建模

Step 4/6 - 跨领域知识注入
  → 从材料信息学引入"组合表示学习"范式
  → 从计算流体力学引入"自适应网格+学习"方法

Step 5/6 - 研究空白识别
  → Gap 1: 针对MEMS工艺波动的不确定性感知深度学习代理
  → Gap 2: 面向多物理场耦合的联合代理模型
  → Gap 3: 工艺-结构-性能全链条统一表示学习

Step 6/6 - 优先级排序
  → 优先级: Gap 1 > Gap 2 > Gap 3 (基于可行性×影响力矩阵)
""",
    "method_design": """
[方法设计 Agent] propose-critique-refine 循环 (3轮):

━━ Round 1: 初步方案 ━━
方案: "基于物理约束Transformer的MEMS工艺-性能不确定性传播模型"
核心思路: 将工艺参数→结构形貌→器件性能映射为序列到序列任务

  [自我批判]
  ✗ Transformer对工艺参数的物理内涵建模不足
  ✗ 训练数据获取成本高(MEMS工艺流片费用)

━━ Round 2: 修订方案 ━━
方案: "物理引导的GNN + 对抗性不确定性量化框架"
改进: (1) GNN编码工艺-结构图, 物理驱动节点特征
      (2) 对抗训练生成工艺扰动场景, 获取不确定性上界

  [自我批判]
  ✗ GNN在工艺链传播中的应用是创新的, 但对抗训练可能过于保守
  ✗ 对于MEMS特有的深宽比效应, 需要额外的几何特征工程

━━ Round 3: 最终方案 ━━
方案: "PIGNN-UP: Physics-Informed Graph Neural Network with Uncertainty Propagation"
创新点:
  1. 物理信息图神经网络编码工艺-结构多尺度关系
  2. 蒙特卡洛Dropout获取认知不确定性, 集成学习获取偶然不确定性
  3. 深宽比自适应的几何增强特征
  4. 小样本迁移框架: 从旧工艺线迁移至新工艺线

  评估: 预期将FEA替代精度提升至R²>0.95, 不确定性校准误差<5%
""",
    "writing_critic_loop": """
[写作 Agent ⇄ 审稿 Agent 组] 闭环修订

━━ Round 1: 初稿 ━━
  [写作 Agent] 生成 Introduction → Methods → Results → Discussion 初稿 (4,500词)
  [Critic-Method] 指出: 方法部分缺少与已有PINN方法的数值对比基线
  [Critic-Experiment] 指出: 实验设置中数据划分策略不合理, 建议时域交叉验证
  [Critic-Writing] 指出: 摘要未突出核心创新, 引言逻辑链不连贯

━━ Round 2: 修订 ━━
  [写作 Agent] 修正: +PINN基线对比, +时域交叉验证, 重写摘要→引言逻辑链
  [Critic-Method] 指出: GNN层数和注意力头数未做消融实验
  [Critic-Experiment] 指出: 添加迁移学习对比(IID vs OOD场景)
  [Critic-Writing] ✓ 通过

━━ Round 3: 修订 ━━
  [写作 Agent] 修正: +消融实验, +OOD迁移评估
  [Critic-Method] ✓ 通过
  [Critic-Experiment] 指出: OOD评估仅用1个目标工艺线, 建议增至3个
  [Critic-Writing] 指出: Discussion对Gap的回应不够有力

━━ Round 4: 终稿 ━━
  [写作 Agent] 修正: +3工艺线迁移实验, 强化Discussion
  [Critic-Method] ✓ 通过
  [Critic-Experiment] ✓ 通过
  [Critic-Writing] ✓ 通过

[审稿收敛] 3/3 审稿角色均通过, 修订完成
[最终输出] 稿件已收敛至 6,200 词, 满足 Nature 系列投稿格式要求
""",
}
