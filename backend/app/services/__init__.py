"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.contract_repo import ContractRepoService
from app.services.parse_config import ParseConfigService
from app.services.element_define import ElementDefineService
from app.services.risk_clause import RiskClauseService
from app.services.annotation_task import AnnotationTaskService
from app.services.annotation_audit import AnnotationAuditService
from app.services.sample_library import SampleLibraryService
from app.services.model_version import ModelVersionService
from app.services.training_task import TrainingTaskService
from app.services.eval_task import EvalTaskService
from app.services.extract_service import ExtractServiceService
from app.services.human_review import HumanReviewService
from app.services.risk_assessment import RiskAssessmentService
from app.services.feedback_loop import FeedbackLoopService
from app.services.compare_diff import CompareDiffService
from app.services.clause_template import ClauseTemplateService
from app.services.notify_center import NotifyCenterService
from app.services.export_center import ExportCenterService
from app.services.data_backup import DataBackupService
from app.services.global_settings import GlobalSettingsService

SERVICES: dict[str, BaseModuleService] = {
    "contract_repo": ContractRepoService(),
    "parse_config": ParseConfigService(),
    "element_define": ElementDefineService(),
    "risk_clause": RiskClauseService(),
    "annotation_task": AnnotationTaskService(),
    "annotation_audit": AnnotationAuditService(),
    "sample_library": SampleLibraryService(),
    "model_version": ModelVersionService(),
    "training_task": TrainingTaskService(),
    "eval_task": EvalTaskService(),
    "extract_service": ExtractServiceService(),
    "human_review": HumanReviewService(),
    "risk_assessment": RiskAssessmentService(),
    "feedback_loop": FeedbackLoopService(),
    "compare_diff": CompareDiffService(),
    "clause_template": ClauseTemplateService(),
    "notify_center": NotifyCenterService(),
    "export_center": ExportCenterService(),
    "data_backup": DataBackupService(),
    "global_settings": GlobalSettingsService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
