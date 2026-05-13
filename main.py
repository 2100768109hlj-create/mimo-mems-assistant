#!/usr/bin/env python3
"""MiMo MEMS Multi-Agent Research Assistant — Terminal Demo"""

import time
import sys
import os

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    os.environ["PYTHONIOENCODING"] = "utf-8"

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.align import Align

console = Console(force_terminal=True)

BANNER = """
+==========================================================+
|  M  M  III  M   M   OOO                                    |
|  MM MM   I   MM MM  O   O    MEMS Micro/Nano Device        |
|  M M M   I   M M M  O   O    Multi-Agent Research          |
|  M   M   I   M   M  O   O    Paper Assistant               |
|  M   M  III  M   M   OOO                                    |
|                                                             |
|     Powered by MiMo-Pro  |  MEMS Research Group 2026        |
+==========================================================+
"""

DEMO_SEARCH_OUTPUT = """
+- Phase 1: Multi-Source Search Agent --------------------+
|                                                          |
|  Round 1/3 -- Initial Keywords                          |
|  +---------------------------------------------------+  |
|  | [arXiv] "MEMS resonator deep learning surrogate"   |  |
|  |        -> 47 results found                         |  |
|  | [IEEE]  "MEMS fabrication process structure"       |  |
|  |        -> 38 results found                         |  |
|  | [SemSch]"inverse design MEMS neural network"        |  |
|  |        -> 52 results found                         |  |
|  +---------------------------------------------------+  |
|                                                          |
|  Round 2/3 -- Keyword Adaptive Refinement               |
|  +---------------------------------------------------+  |
|  | [arXiv] "physics-informed neural network MEMS"     |  |
|  |        -> 41 results found                         |  |
|  | [IEEE]  "deep learning MEMS process optimization"  |  |
|  |        -> 35 results found                         |  |
|  | [SemSch]"surrogate model accelerometer PINN"        |  |
|  |        -> 49 results found                         |  |
|  +---------------------------------------------------+  |
|                                                          |
|  Round 3/3 -- Aggregation & Supplementary                |
|  +---------------------------------------------------+  |
|  | Cross-source dedup: 137 -> 112 unique papers       |  |
|  | Domains: Resonator | Accelerometer | Process       |  |
|  |         | Surrogate | PINN | Inverse Design        |  |
|  +---------------------------------------------------+  |
|                                                          |
|  [OK] Search complete: 112 papers -> KB | ~45K tokens    |
+----------------------------------------------------------+
"""

DEMO_FILTER_OUTPUT = """
+- Phase 2: Intelligent Filter Agent --------------------+
|                                                          |
|  4-Dimension Scoring Model:                              |
|  +---------------------------------------------------+  |
|  | [Relevance]       Semantic match + keyword coverage |  |
|  | [Method Novelty]  First appearance time + novelty   |  |
|  | [Citation Impact] Weighted citations + journal IF   |  |
|  | [Reproducibility] Code/data/model availability      |  |
|  +---------------------------------------------------+  |
|                                                          |
|  Top-12 Filter Results:                                  |
|  +------+--------------------------------------+------+  |
|  | Rank | Title                                |Score |  |
|  +------+--------------------------------------+------+  |
|  |  1   | PINN for MEMS Resonator Frequency... | 91.2 |  |
|  |  2   | DeepONet Surrogate Microresonator... | 88.7 |  |
|  |  3   | GNN for MEMS Process Optimization... | 87.3 |  |
|  |  4   | Transfer Learning Accelerometer..... | 85.9 |  |
|  |  5   | RL for MEMS Inverse Design.......... | 84.1 |  |
|  |  6   | Bayesian Optimization MEMS Fab...... | 82.8 |  |
|  |  7   | Multi-fidelity Surrogate MEMS FEA... | 80.5 |  |
|  |  8   | Data-driven MEMS Materials.......... | 79.2 |  |
|  |  9   | PINN Accelerometer Design Space..... | 77.6 |  |
|  | 10   | Uncertainty Quantification MEMS..... | 76.1 |  |
|  | 11   | Foundation Model for Microsystems... | 74.3 |  |
|  | 12   | Contrastive Learning MEMS Device.... | 72.8 |  |
|  +------+--------------------------------------+------+  |
|                                                          |
|  [OK] Filter complete: Top-12 -> DeepRead | ~16K tokens  |
+----------------------------------------------------------+
"""

DEMO_DEEP_READ_OUTPUT = """
+- Phase 3: Deep Read Agent Pool (4 parallel) -----------+
|                                                          |
|  +--------------+--------------+--------------+-------+  |
|  |  Agent-1     |  Agent-2     |  Agent-3     | Agt-4 |  |
|  |  (3 papers)  |  (3 papers)  |  (3 papers)  | (3 p) |  |
|  +--------------+--------------+--------------+-------+  |
|  | OK P1: prob  | OK P4: prob  | OK P7: prob  | OK P10|  |
|  | OK P1: meth  | OK P4: meth  | OK P7: meth  | OK P10|  |
|  | OK P1: data  | OK P4: data  | OK P7: data  | OK P10|  |
|  | OK P1: limit | OK P4: limit | OK P7: limit | OK P10|  |
|  | OK P2: ...   | OK P5: ...   | OK P8: ...   | OK P11|  |
|  | OK P3: ...   | OK P6: ...   | OK P9: ...   | OK P12|  |
|  +--------------+--------------+--------------+-------+  |
|                                                          |
|  Structured Extraction (6 fields/paper):                  |
|  [problem] [methodology] [dataset]                        |
|  [limitations] [key_results] [future_work]                |
|                                                          |
|  [OK] 12/12 papers | 72 entries -> Knowledge Base         |
|  [OK] Token cost: ~85K tokens                            |
+----------------------------------------------------------+
"""

DEMO_REVIEW_OUTPUT = """
+- Phase 4: Review Agent (6-step chain reasoning) -------+
|                                                          |
|  + Step 1/6: Cross-paper Contrastive Analysis ------+   |
|  | -> 3 major method clusters identified:           |   |
|  |   A: PINN / Physics-informed series (4 papers)   |   |
|  |   B: GNN structure-performance mapping (3)       |   |
|  |   C: Bayesian optimization / Inverse design (3)  |   |
|  |   D: Multi-fidelity / Transfer learning (2)      |   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Step 2/6: Method Evolution Summary -------------+    |
|  | -> 2019-2021: Traditional surrogates (Kriging,GP)|   |
|  | -> 2022-2023: DL surrogates (PINN, DeepONet)     |   |
|  | -> 2024:      Multi-fidelity fusion + foundation |   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Step 3/6: Common Defects Extraction ------------+    |
|  | -> Defect [1]: 80% validate single geometry only |   |
|  | -> Defect [2]: No process uncertainty propagation|   |
|  | -> Defect [3]: Multi-physics coupling underserved|   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Step 4/6: Cross-domain Knowledge Injection ------+   |
|  | -> Materials informatics: combinatorial repr.    |   |
|  | -> Computational fluids: adaptive mesh+learning  |   |
|  | -> Graph learning: heterogeneous GAT             |   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Step 5/6: Research Gap Identification ----------+    |
|  | -> GAP-1 [Critical]: Uncertainty-aware DL proxy   |   |
|  | -> GAP-2 [High]:     Multi-physics joint surrogate|   |
|  | -> GAP-3 [Medium]:   Unified process-struct-perf  |   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Step 6/6: Priority Ranking --------------------+     |
|  | -> Feasibility x Impact Matrix:                |     |
|  |   GAP-1: F=0.75 I=0.90 -> Score=0.675 [P1]     |     |
|  |   GAP-2: F=0.60 I=0.85 -> Score=0.510 [P2]     |     |
|  |   GAP-3: F=0.50 I=0.80 -> Score=0.400 [P3]     |     |
|  +--------------------------------------------------+   |
|                                                          |
|  [OK] Review done: 3 gaps | ~68K tokens                  |
+----------------------------------------------------------+
"""

DEMO_METHOD_DESIGN_OUTPUT = """
+- Phase 5: Method Design Agent (propose-critique-refine) --+
|                                                          |
|  Target Gap: GAP-1 - Uncertainty-aware MEMS DL proxy      |
|                                                          |
|  + Round 1/3: Initial Proposal --------------------+     |
|  | Proposal:                                       |     |
|  |   "Physics-constrained Transformer for MEMS      |     |
|  |    process-performance uncertainty propagation"  |     |
|  |                                                  |     |
|  | Self-Critique:                                   |     |
|  |   X Transformer lacks physical interpretability  |     |
|  |   X Training data cost high (MEMS fab runs)      |     |
|  +--------------------------------------------------+     |
|                                                          |
|  + Round 2/3: Revised Proposal --------------------+    |
|  | Proposal:                                       |     |
|  |   "Physics-guided GNN + adversarial UQ framework"|     |
|  |                                                  |     |
|  | Self-Critique:                                   |     |
|  |   X Adversarial training may be too conservative |     |
|  |   X Aspect-ratio effects need extra feat. eng.   |     |
|  |   OK Physics guidance improved data efficiency   |     |
|  +--------------------------------------------------+     |
|                                                          |
|  + Round 3/3: Final Method -- PIGNN-UP --------+         |
|  | Proposal:                                          |   |
|  |   "PIGNN-UP: Physics-Informed Graph Neural          |   |
|  |    Network with Uncertainty Propagation"            |   |
|  |                                                     |   |
|  | Innovations:                                        |   |
|  |   (1) Physics-informed GNN for proc-struct mapping  |   |
|  |   (2) MC Dropout + Ensemble dual UQ                 |   |
|  |   (3) Aspect-ratio adaptive geometric features      |   |
|  |   (4) Few-shot cross-process-line transfer          |   |
|  |                                                     |   |
|  | Expected: R^2 > 0.95, UQ Calib. Error < 5%           |   |
|  +-----------------------------------------------------+   |
|                                                          |
|  [OK] Design done: 1 final method | ~35K tokens          |
+----------------------------------------------------------+
"""

DEMO_WRITING_OUTPUT = """
+- Phase 6: Writing <-> Critic Group (closed-loop revision) -+
|                                                          |
|  + Round 1/4: Initial Draft ------------------------+   |
|  | [Writer]  Intro -> Methods -> Results -> Discuss  |   |
|  |           Draft (4,821 words)                      |   |
|  | [Critic-Method]     X Missing PINN baseline        |   |
|  | [Critic-Experiment] X Data split unreasonable      |   |
|  | [Critic-Writing]    X Abstract + intro issues      |   |
|  +--------------------------------------------------+   |
|                                                          |
|  + Round 2/4: Revision ----------------------------+    |
|  | [Writer]  Fix: +PINN baseline, +time CV,         |    |
|  |           Rewrite abstract->intro (5,204 words)   |    |
|  | [Critic-Method]     X Missing ablation study      |    |
|  | [Critic-Experiment] X Need IID/OOD transfer test  |    |
|  | [Critic-Writing]    OK Passed                     |    |
|  +--------------------------------------------------+   |
|                                                          |
|  + Round 3/4: Revision ----------------------------+    |
|  | [Writer]  Fix: +ablation, +OOD eval               |    |
|  |           (5,718 words)                            |    |
|  | [Critic-Method]     OK Passed                     |    |
|  | [Critic-Experiment] X OOD: 1 line only, need >=3  |    |
|  | [Critic-Writing]    X Discussion gap response weak |    |
|  +--------------------------------------------------+   |
|                                                          |
|  + Round 4/4: Final -- Review Converged --------+       |
|  | [Writer]  Fix: +3 process lines, strengthen Disc  |   |
|  |           Final: 6,203 words                       |   |
|  | [Critic-Method]     OK Passed                     |   |
|  | [Critic-Experiment] OK Passed                     |   |
|  | [Critic-Writing]    OK Passed                     |   |
|  |                                                    |   |
|  |  [Reviewers Converged] 3/3 passed -> Stop          |   |
|  +----------------------------------------------------+   |
|                                                          |
|  [OK] Revision complete: 4 rounds | ~140K tokens         |
+----------------------------------------------------------+
"""

DEMO_SUMMARY = """
+==========================================================+
|               Pipeline Execution Summary                   |
+==========================================================+
|                                                           |
|  Phase 1 - Search Agent     OK  112 papers  |  ~45K tok  |
|  Phase 2 - Filter Agent     OK   12 papers  |  ~16K tok  |
|  Phase 3 - DeepRead Pool    OK   72 entries |  ~85K tok  |
|  Phase 4 - Review Agent     OK    3 gaps    |  ~68K tok  |
|  Phase 5 - Method Designer  OK    1 method  |  ~35K tok  |
|  Phase 6 - Write<>Critic    OK   4 rounds   | ~140K tok  |
|                                                           |
|  -------------------------------------------------------  |
|  Total per paper: ~389K tokens                             |
|  6 Agents collaborated, outputs written to shared KB       |
|                                                           |
|  Efficiency Gains:                                         |
|     Lit review: 2-3 weeks -> 2-3 days (10x faster)        |
|     New capability: Systematic self-review (was missing)   |
|     Expected hit rate: Significantly improved              |
|                                                           |
+==========================================================+
"""


def slow_print(text: str, delay: float = 0.003):
    for line in text.split("\n"):
        console.print(line)
        time.sleep(delay)


def show_phase_panel(title: str, content: str, color: str = "cyan", delay: float = 0.8):
    console.print()
    time.sleep(delay)
    console.print(Panel(content.strip(), title=title, border_style=color))
    time.sleep(delay * 1.5)


def show_arch():
    console.print(Panel(
        """
  +----------+    +----------+    +----------------+
  | Search   |--->| Filter   |--->| DeepRead Pool  |
  | (multi-  |    | (4-dim   |    | (parallel      |
  |  source) |    |  scoring)|    |  processing)   |
  +----------+    +----------+    +-------+--------+
                                          |
                                          v
  +----------+    +----------+    +----------------+
  |Writing<> |<---|Method    |<---|  Review Agent  |
  |Critic    |    |Design    |    |  (chain        |
  |(revision)|    |(p-c-r)   |    |   reasoning)   |
  +----------+    +----------+    +----------------+

  Main Inference: MiMo-Pro (long-chain reasoning)
  Shared Knowledge Base: structured memory throughout pipeline
  Token Management: incremental tracking + budget control
        """.strip(),
        title="System Architecture: 6-Agent Collaboration Pipeline",
        border_style="magenta",
    ))


def run_demo(topic: str = "MEMS Resonator Frequency Prediction with DL Surrogates", fast: bool = False):
    speed = 0.3 if fast else 1.0

    console.clear()
    console.print()
    console.print(Align.center(Text(BANNER, style="bold cyan")))
    time.sleep(speed)

    show_arch()
    time.sleep(speed * 2)

    show_phase_panel("Phase 1/6: Multi-Source Search Agent", DEMO_SEARCH_OUTPUT, "cyan", speed)
    time.sleep(speed)

    show_phase_panel("Phase 2/6: Intelligent Filter Agent", DEMO_FILTER_OUTPUT, "blue", speed)
    time.sleep(speed)

    show_phase_panel("Phase 3/6: Deep Read Agent Pool", DEMO_DEEP_READ_OUTPUT, "green", speed)
    time.sleep(speed)

    show_phase_panel("Phase 4/6: Review Agent (Chain Reasoning)", DEMO_REVIEW_OUTPUT, "yellow", speed)
    time.sleep(speed)

    show_phase_panel("Phase 5/6: Method Design Agent", DEMO_METHOD_DESIGN_OUTPUT, "red", speed)
    time.sleep(speed)

    show_phase_panel("Phase 6/6: Writing <-> Critic Loop", DEMO_WRITING_OUTPUT, "magenta", speed)
    time.sleep(speed * 2)

    console.print()
    console.print(Panel(DEMO_SUMMARY.strip(), border_style="green"))
    console.print()

    token_table = Table(title="Token Consumption Breakdown", box=box.ROUNDED)
    token_table.add_column("Phase", style="cyan")
    token_table.add_column("Agent", style="magenta")
    token_table.add_column("Tokens", justify="right", style="yellow")
    token_table.add_column("Share", justify="right", style="green")

    rows = [
        ("Phase 1", "Search Agent", "45,000", "11.6%"),
        ("Phase 2", "Filter Agent", "16,000", "4.1%"),
        ("Phase 3", "DeepRead Pool (x4)", "85,000", "21.9%"),
        ("Phase 4", "Review Agent", "68,000", "17.5%"),
        ("Phase 5", "Method Designer", "35,000", "9.0%"),
        ("Phase 6", "Writing<->Critic", "140,000", "36.0%"),
    ]
    for row in rows:
        token_table.add_row(*row)
    token_table.add_section()
    token_table.add_row("[bold]Total[/bold]", "", "[bold]389,000[/bold]", "[bold]100%[/bold]")

    console.print(token_table)
    console.print()

    console.print(Panel(
        f"Research Direction: {topic}\n\n"
        "Estimated Usage:\n"
        "  Per paper full pipeline: ~800K tokens\n"
        "  Per direction 2-3 iterations: ~2.5M tokens\n"
        "  Monthly (5-person group): 15-25M tokens\n\n"
        "Efficiency Comparison:\n"
        "  Lit review: 2-3 weeks -> 2-3 days\n"
        "  Self-review: from zero to systematic\n"
        "  Submission hit rate: expected significant improvement\n\n"
        "Powered by MiMo  |  MEMS Group @ 2026",
        title="Deployment Info",
        border_style="cyan",
    ))

    console.print()
    console.print("[bold green][OK] Demo completed — All Agent workflows displayed[/bold green]")
    console.print()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="MiMo MEMS Multi-Agent Research Assistant Demo")
    parser.add_argument("--topic", "-t", type=str,
                        default="MEMS Resonator Frequency Prediction with DL Surrogates",
                        help="Research topic")
    parser.add_argument("--fast", "-f", action="store_true",
                        help="Fast mode (reduce animation delays)")
    args = parser.parse_args()

    try:
        run_demo(topic=args.topic, fast=args.fast)
    except KeyboardInterrupt:
        console.print("\n[yellow]Demo interrupted[/yellow]")
        sys.exit(0)
