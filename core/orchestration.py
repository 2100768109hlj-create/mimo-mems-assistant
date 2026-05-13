import time
import random
from typing import Callable, List
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn

from config import OrchestrationConfig, DEFAULT_CONFIG
from core.knowledge_base import KnowledgeBase, PaperRecord
from core.llm import LLMInterface, DEMO_RESPONSES
from agents.search import SearchAgent
from agents.filter import FilterAgent
from agents.deep_read import DeepReadPool
from agents.review import ReviewAgent
from agents.method_design import MethodDesignAgent
from agents.writing_critic import WritingCriticLoop


class AgentOrchestrator:
    def __init__(self, config: OrchestrationConfig = DEFAULT_CONFIG):
        self.config = config
        self.kb = KnowledgeBase()
        self.llm = LLMInterface(config)
        self.console = Console()

    def run_pipeline(
        self,
        topic: str,
        search_callback: Callable = None,
        filter_callback: Callable = None,
        deep_read_callback: Callable = None,
        review_callback: Callable = None,
        design_callback: Callable = None,
        writing_callback: Callable = None,
    ) -> dict:
        pipeline_start = time.time()

        self.console.print()
        self.console.print(Panel.fit(
            f"[bold cyan]MiMo MEMS 多Agent科研助手[/bold cyan]\n"
            f"[dim]主推理模型: MiMo-Pro | 目标领域: MEMS微纳器件[/dim]\n"
            f"[dim]研究方向: {topic}[/dim]",
            border_style="cyan",
        ))

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console,
        ) as progress:
            pipeline = progress.add_task("[cyan]Pipeline 总进度", total=100)

            # Phase 1: Search
            progress.update(pipeline, description="[bold]Phase 1/6: 多源检索 Agent[/bold]")
            search_results = self._run_search(topic)
            progress.update(pipeline, advance=15)
            if search_callback:
                search_callback()

            # Phase 2: Filter
            progress.update(pipeline, description="[bold]Phase 2/6: 智能筛选 Agent[/bold]")
            top_k = self._run_filter(search_results)
            progress.update(pipeline, advance=15)
            if filter_callback:
                filter_callback()

            # Phase 3: Deep Read
            progress.update(pipeline, description="[bold]Phase 3/6: 精读 Agent 池[/bold]")
            self._run_deep_read(top_k)
            progress.update(pipeline, advance=20)
            if deep_read_callback:
                deep_read_callback()

            # Phase 4: Review
            progress.update(pipeline, description="[bold]Phase 4/6: 综述 Agent (长链推理)[/bold]")
            gaps = self._run_review()
            progress.update(pipeline, advance=20)
            if review_callback:
                review_callback()

            # Phase 5: Method Design
            progress.update(pipeline, description="[bold]Phase 5/6: 方法设计 Agent[/bold]")
            self._run_method_design(gaps)
            progress.update(pipeline, advance=15)
            if design_callback:
                design_callback()

            # Phase 6: Writing ⇄ Critic
            progress.update(pipeline, description="[bold]Phase 6/6: 写作⇄审稿闭环[/bold]")
            self._run_writing_critic()
            progress.update(pipeline, advance=15)
            if writing_callback:
                writing_callback()

        elapsed = time.time() - pipeline_start
        token_total = self.kb.get_token_usage()

        self.console.print()
        self.console.print(Panel.fit(
            f"[bold green]Pipeline 执行完成[/bold green]\n"
            f"总耗时: {elapsed:.1f}s (模拟) | 实际预估: {elapsed * 150:.0f}s\n"
            f"总 Token 消耗: {token_total:,} | 知识库条目: {self.kb.count()}",
            border_style="green",
        ))

        return self.kb.summary()

    def _run_search(self, topic: str) -> List[PaperRecord]:
        agent = SearchAgent(self.kb, self.llm, self.config)
        return agent.search(topic)

    def _run_filter(self, papers: List[PaperRecord]) -> List[PaperRecord]:
        agent = FilterAgent(self.kb, self.llm, self.config)
        return agent.filter(papers)

    def _run_deep_read(self, papers: List[PaperRecord]):
        pool = DeepReadPool(self.kb, self.llm, self.config)
        pool.process(papers)

    def _run_review(self) -> dict:
        agent = ReviewAgent(self.kb, self.llm, self.config)
        return agent.review()

    def _run_method_design(self, gaps: dict):
        agent = MethodDesignAgent(self.kb, self.llm, self.config)
        agent.design(gaps)

    def _run_writing_critic(self):
        loop = WritingCriticLoop(self.kb, self.llm, self.config)
        loop.run()
