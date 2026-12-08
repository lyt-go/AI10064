"""样本库领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SampleLibraryService(BaseModuleService):
    MODULE = "sample_library"
    ENTITY = "训练样本"
    OPERATION_TERM = "锁定样本"
    ACTION_HOLD = None
    LIST_FIELDS = ["样本ID", "合同摘要", "要素标签", "风险标签", "来源批次", "标注人", "审核状态", "使用次数"]
    REQUIRED_FIELDS = ["样本ID", "合同摘要", "要素标签"]
    STATUS_ORDER = ["已入库", "已锁定", "已淘汰"]
    ACTION_RULES = {"锁定样本": "已锁定", "淘汰样本": "已淘汰", "恢复样本": "已入库"}
    NEGATIVE_ACTIONS = []
