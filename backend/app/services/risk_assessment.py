"""风险评估领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RiskAssessmentService(BaseModuleService):
    MODULE = "risk_assessment"
    ENTITY = "评估报告"
    OPERATION_TERM = "生成评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["报告编号", "合同名称", "风险等级", "风险条款数", "主要风险", "缓释建议", "评估时间", "报告状态"]
    REQUIRED_FIELDS = ["报告编号", "合同名称", "风险等级"]
    STATUS_ORDER = ["生成中", "已完成", "已发布"]
    ACTION_RULES = {"生成评估": "生成中", "发布评估": "已发布", "导出报告": "已完成"}
    NEGATIVE_ACTIONS = []
