"""要素定义领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ElementDefineService(BaseModuleService):
    MODULE = "element_define"
    ENTITY = "要素模板"
    OPERATION_TERM = "启用要素"
    ACTION_HOLD = None
    LIST_FIELDS = ["要素编号", "要素名称", "要素类型", "提取规则", "是否必填", "关联条款", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["要素编号", "要素名称", "要素类型"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用要素": "已启用", "停用要素": "已停用", "更新规则": "已启用"}
    NEGATIVE_ACTIONS = ["停用要素"]
