"""风险条款领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RiskClauseService(BaseModuleService):
    MODULE = "risk_clause"
    ENTITY = "风险类别"
    OPERATION_TERM = "启用类别"
    ACTION_HOLD = None
    LIST_FIELDS = ["类别编码", "风险名称", "严重等级", "典型条款", "法律依据", "防范建议", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["类别编码", "风险名称", "严重等级"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用类别": "已启用", "停用类别": "已停用", "更新依据": "已启用"}
    NEGATIVE_ACTIONS = ["停用类别"]
