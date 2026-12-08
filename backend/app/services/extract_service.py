"""要素提取领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ExtractServiceService(BaseModuleService):
    MODULE = "extract_service"
    ENTITY = "提取任务"
    OPERATION_TERM = "提交提取"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务编号", "目标合同", "提取模型", "提取状态", "提取耗时", "提交人", "提交时间", "是否人工复核"]
    REQUIRED_FIELDS = ["任务编号", "目标合同", "提取模型"]
    STATUS_ORDER = ["排队中", "提取中", "已完成", "提取失败"]
    ACTION_RULES = {"提交提取": "排队中", "重新提取": "已完成", "查看结果": "已完成"}
    NEGATIVE_ACTIONS = []
