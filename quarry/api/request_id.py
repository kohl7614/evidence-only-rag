"""请求 ID 校验：客户端可以传，但必须是 UUID。

查询日志表的 request_id 列是 UUID；以前直接使用请求头，传非 UUID 时
日志写入会失败，响应里也留下一个无法回查的 ID。无效时在这里重新生成。
"""
from __future__ import annotations

from uuid import UUID, uuid4


def normalize_request_id(value: str | None) -> str:
    if value:
        try:
            return str(UUID(value))
        except (AttributeError, TypeError, ValueError):
            pass
    return str(uuid4())
