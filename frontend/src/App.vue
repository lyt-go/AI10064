<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">智能合同要素提取与审查系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">对法律合同进行自动要素提取和风险识别，法务标注合同要素和风险条款，训练提取模型后自动解析合同结构化信息，经律师复核提取准确性和风险评估结论。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "合同库", path: "/contract_repo" }, { label: "解析配置", path: "/parse_config" }, { label: "要素定义", path: "/element_define" }, { label: "风险条款", path: "/risk_clause" }, { label: "标注任务", path: "/annotation_task" }, { label: "标注审核", path: "/annotation_audit" }, { label: "样本库", path: "/sample_library" }, { label: "模型版本", path: "/model_version" }, { label: "训练任务", path: "/training_task" }, { label: "模型评估", path: "/eval_task" }, { label: "要素提取", path: "/extract_service" }, { label: "人工复核", path: "/human_review" }, { label: "风险评估", path: "/risk_assessment" }, { label: "反馈改进", path: "/feedback_loop" }, { label: "合同比对", path: "/compare_diff" }, { label: "条款模板", path: "/clause_template" }, { label: "通知中心", path: "/notify_center" }, { label: "数据导出", path: "/export_center" }, { label: "数据备份", path: "/data_backup" }, { label: "全局设置", path: "/global_settings" }]
</script>
