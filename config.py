from dataclasses import dataclass, field
from typing import List


@dataclass
class LLMConfig:
    provider: str = "mimo"
    model: str = "mimo-pro"
    api_key: str = ""
    base_url: str = "https://api.mimo.xiaomi.com/v1"
    max_tokens: int = 32000
    temperature: float = 0.3


@dataclass
class SearchConfig:
    sources: List[str] = field(default_factory=lambda: [
        "arxiv",
        "ieee_xplore",
        "semantic_scholar",
    ])
    max_results_per_source: int = 60
    keyword_refinement_rounds: int = 3
    date_range_days: int = 365


@dataclass
class FilterConfig:
    dimensions: List[str] = field(default_factory=lambda: [
        "relevance",
        "method_novelty",
        "citation_impact",
        "reproducibility",
    ])
    top_k: int = 12


@dataclass
class DeepReadConfig:
    pool_size: int = 4
    max_papers_per_agent: int = 12
    extraction_fields: List[str] = field(default_factory=lambda: [
        "problem_statement",
        "methodology",
        "dataset",
        "limitations",
        "key_results",
        "future_work",
    ])


@dataclass
class ReviewConfig:
    chain_steps: int = 6
    comparative_analysis: bool = True
    gap_identification: bool = True


@dataclass
class MethodDesignConfig:
    critique_rounds: int = 3
    alternatives_count: int = 3


@dataclass
class WritingCriticConfig:
    revision_rounds: int = 4
    critic_roles: List[str] = field(default_factory=lambda: [
        "method",
        "experiment",
        "writing",
    ])


@dataclass
class OrchestrationConfig:
    llm: LLMConfig = field(default_factory=LLMConfig)
    search: SearchConfig = field(default_factory=SearchConfig)
    filter: FilterConfig = field(default_factory=FilterConfig)
    deep_read: DeepReadConfig = field(default_factory=DeepReadConfig)
    review: ReviewConfig = field(default_factory=ReviewConfig)
    method_design: MethodDesignConfig = field(default_factory=MethodDesignConfig)
    writing_critic: WritingCriticConfig = field(default_factory=WritingCriticConfig)
    log_level: str = "INFO"


DEFAULT_CONFIG = OrchestrationConfig()
