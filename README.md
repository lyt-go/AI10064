# 智能合同要素提取与审查系统

对法律合同进行自动要素提取和风险识别，法务标注合同要素和风险条款，训练提取模型后自动解析合同结构化信息，经律师复核提取准确性和风险评估结论。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 合同库 | `contract_repo` | 合同档案 | 档案编号、合同名称、合同类型 |
| 解析配置 | `parse_config` | 解析规则 | 规则名称、适用合同类型、提取要素 |
| 要素定义 | `element_define` | 要素模板 | 要素编号、要素名称、要素类型 |
| 风险条款 | `risk_clause` | 风险类别 | 类别编码、风险名称、严重等级 |
| 标注任务 | `annotation_task` | 标注批次 | 批次名称、合同数量、标注规范 |
| 标注审核 | `annotation_audit` | 审核记录 | 审核对象、审核人、合格率 |
| 样本库 | `sample_library` | 训练样本 | 样本ID、合同摘要、要素标签 |
| 模型版本 | `model_version` | 模型版本 | 版本号、模型架构、训练样本量 |
| 训练任务 | `training_task` | 训练任务 | 任务名称、目标模型、训练数据量 |
| 模型评估 | `eval_task` | 评估报告 | 评估模型、测试集、要素准确率 |
| 要素提取 | `extract_service` | 提取任务 | 任务编号、目标合同、提取模型 |
| 人工复核 | `human_review` | 复核复核记录 | 复核编号、提取结果、复核人 |
| 风险评估 | `risk_assessment` | 评估报告 | 报告编号、合同名称、风险等级 |
| 反馈改进 | `feedback_loop` | 反馈记录 | 记录编号、提取结果、问题类型 |
| 合同比对 | `compare_diff` | 比对任务 | 任务编号、合同A、合同B |
| 条款模板 | `clause_template` | 模板库 | 模板名称、适用类型、条款内容 |
| 通知中心 | `notify_center` | 通知记录 | 通知类型、接收人、通知内容 |
| 数据导出 | `export_center` | 导出任务 | 任务名称、导出内容、数据格式 |
| 数据备份 | `data_backup` | 备份任务 | 任务名称、备份类型、备份范围 |
| 全局设置 | `global_settings` | 系统参数 | 参数名称、参数值、参数说明 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。

## 工作台使用

分类器在本机用带标签的反馈样本构建 TF-IDF 向量，按余弦相似度寻找邻近样本。样本不足或类别分数接近时转人工复核，复核记录会进入后续预测。无需模型密钥。
