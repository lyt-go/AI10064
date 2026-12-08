"""合同比对领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class CompareDiffService(BaseModuleService):
    MODULE = "compare_diff"
    ENTITY = "比对任务"
    OPERATION_TERM = "启动比对"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务编号", "合同A", "合同B", "比对维度", "差异数量", "主要差异", "比对时间", "任务状态"]
    REQUIRED_FIELDS = ["任务编号", "合同A", "合同B"]
    STATUS_ORDER = ["已完成", "比对失败"]
    ACTION_RULES = {"启动比对": "比对失败", "查看结果": "比对失败", "导出比对": "比对失败"}
    NEGATIVE_ACTIONS = []
