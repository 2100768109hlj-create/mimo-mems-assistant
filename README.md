# MiMo MEMS 多Agent科研论文助手

> **Multi-Agent Research Paper Assistant for MEMS Micro/Nano Devices**
>
> 主推理模型: MiMo-Pro | 目标领域: MEMS 微纳器件 | 构建者: MEMS Research Group

---

## 概述

面向 MEMS 微纳器件研究的多 Agent 协作科研论文助手。由 **MiMo** 作为主推理模型驱动，通过 6 个专业 Agent 的分工协作 + 长链推理，将文献综述-空白识别-方法设计-论文写作-自审修订的全流程自动化。

### 核心痛点

MEMS 研究是典型的跨学科领域，文献分散在 JMEMS、Sensors and Actuators、IEEE MEMS 等机械/电学/材料类期刊；引入深度学习后还需同步追踪 arXiv 上的 surrogate model、PINN、inverse design 等方法。一个研究方向每周新增文献 50+ 篇，传统科研流程下文献综述占博士生 30% 以上时间，跨领域 gap 识别全靠人工，论文初稿后缺乏系统自审环节。

### 解决方案

6 个专业 Agent 分工协作，各司其职：

| Agent | 角色 | 核心能力 |
|-------|------|----------|
| 检索 Agent | 多源文献搜索 | arXiv / IEEE Xplore / Semantic Scholar 跨源检索，多轮关键词自适应拓展 |
| 筛选 Agent | 智能排序过滤 | 4 维打分 (相关性/新颖性/影响力/可复现性)，输出 Top-K |
| 精读 Agent 池 | 并行结构化提取 | 4 线程并行处理 30-50 篇，提取 problem/method/dataset/limitations 等 |
| 综述 Agent | 长链推理综述 | 6 步推理: 对比→演进→缺陷→知识注入→空白识别→优先级排序 |
| 方法设计 Agent | 提出候选方案 | Propose-Critique-Refine 3 轮循环，自我批判收敛 |
| 写作⇄审稿组 | 闭环修订 | 方法/实验/写作三角色 critic，3-5 轮 revise 直到审稿通过 |

### 系统架构

```
  ┌──────────┐    ┌──────────┐    ┌──────────────┐
  │ 检索Agent │───▶│ 筛选Agent │───▶│ 精读Agent池  │
  │ (多源检索) │    │ (四维打分) │    │ (并行处理)    │
  └──────────┘    └──────────┘    └──────┬───────┘
                                         │
                                         ▼
  ┌──────────┐    ┌──────────┐    ┌──────────────┐
  │写作⇄审稿组│◀───│方法设计   │◀───│  综述Agent   │
  │ (闭环修订) │    │(p-c-r循环)│    │ (长链推理)    │
  └──────────┘    └──────────┘    └──────────────┘

  共享知识库贯穿全流程，各 Agent 产出即时同步
```

### Token 消耗与效率

| 指标 | 数值 |
|------|------|
| 单论文完整流程 | ~800K tokens |
| 单方向 2-3 次迭代 | ~2.5M tokens |
| 月消耗 (5人小组) | 15-25M tokens |
| 文献综述周期 | 2-3 周 → 2-3 天 (10x 加速) |
| 新增自审环节 | 从无到有 |

---

## 快速开始

### 环境要求

- Python 3.10+
- pip

### 安装

```bash
pip install -r requirements.txt
```

### 运行演示

```bash
# 默认演示 (MEMS 微谐振器频率预测)
python main.py

# 指定研究方向
python main.py --topic "MEMS加速度计深度学习代理模型"

# 快速模式 (减少动画延迟)
python main.py --fast

# 查看帮助
python main.py --help
```

---

## 项目结构

```
mems-agent-assistant/
├── main.py                  # CLI 入口 + 演示脚本
├── config.py                # 全局配置 (LLM/检索/筛选/精读/综述/设计/写作)
├── requirements.txt         # Python 依赖
├── core/
│   ├── __init__.py
│   ├── knowledge_base.py    # 共享知识库 (文献存储/结构化信息/Token追踪)
│   ├── llm.py               # LLM 接口 + 演示响应模板
│   └── orchestration.py     # Agent 编排引擎 (6阶段流水线)
└── agents/
    ├── __init__.py
    ├── search.py            # 检索 Agent (多源 + 关键词自适应)
    ├── filter.py            # 筛选 Agent (四维评分)
    ├── deep_read.py         # 精读 Agent 池 (并行结构化提取)
    ├── review.py            # 综述 Agent (6步长链推理)
    ├── method_design.py     # 方法设计 Agent (propose-critique-refine)
    └── writing_critic.py    # 写作⇄审稿闭环 (3角色 critic 修订)
```

---

## 应用方向 (已在 MEMS 研究小组试运行)

- 微谐振器频率预测
- MEMS 工艺-结构-性能关系建模
- 加速度计深度学习代理模型
- 多物理场耦合仿真替代模型

---

## 技术栈

- **主推理模型**: MiMo-Pro (长链推理)
- **文献源**: arXiv API, IEEE Xplore, Semantic Scholar
- **框架**: Python 3.10+, Rich (终端美化)
- **知识管理**: 结构化共享知识库
- **质量保证**: 多角色 Critic System

---

*Powered by MiMo · MEMS Research Group · 2026*
