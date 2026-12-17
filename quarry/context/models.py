"""证据、引用与事实：平台交付给上游的数据形状。"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from uuid import UUID


@dataclass
class Citation:
    """一条引用。上游用它渲染来源卡片、跳转原文。"""

    document_id: UUID
    source_uri: str
    title: str | None
    url: str | None
    license: str | None
    heading_path: list[str]
    char_start: int
    char_end: int
    locator_kind: str
    verified_at: date | None = None


@dataclass
class FactRef:
    """证据里用到的一个易变数值。上游写答案时，这类数值只能从这里取。"""

    ref: str
    entity: str
    attribute: str
    label: str
    qualifier: str
    value: str
    status: str
    verified_at: date | None
    source_url: str | None
    written_values: list[str]


@dataclass
class Evidence:
    """一条证据 = 命中块 + 上下文 + 引用 + 分数 + 事实。"""

    chunk_id: str
    text: str
    context: str
    context_level: str
    citation: Citation

    score: float
    rerank_score: float | None
    dense_score: float | None
    sparse_score: float | None
    dense_rank: int | None
    sparse_rank: int | None
    sibling_hits: int
    facts: list[FactRef] = field(default_factory=list)
