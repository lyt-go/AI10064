"""合同库领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ContractRepoService(BaseModuleService):
    MODULE = "contract_repo"
    ENTITY = "合同档案"
    OPERATION_TERM = "提交解析"
    ACTION_HOLD = None
    LIST_FIELDS = ["档案编号", "合同名称", "合同类型", "签约方", "签署日期", "有效期", "合同状态", "负责人"]
    REQUIRED_FIELDS = ["档案编号", "合同名称", "合同类型"]
    STATUS_ORDER = ["已存储", "已解析", "已归档", "已终止"]
    ACTION_RULES = {"提交解析": "已解析", "归档合同": "已归档", "标记终止": "已终止"}
    NEGATIVE_ACTIONS = []
