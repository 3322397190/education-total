<template>
  <div class="instruction-panel">
    <!-- 步骤标题区 -->
    <div class="step-header">
      <div class="step-num-tag">步骤 {{ stepIndex + 1 }} / {{ totalSteps }}</div>
      <h2 class="step-title">{{ step.title }}</h2>
      <div class="step-objective">
        <el-icon><Aim /></el-icon>
        <span>{{ step.objective }}</span>
      </div>
    </div>

    <!-- 知识讲解 -->
    <el-card shadow="never" class="explain-card">
      <template #header>
        <div class="card-header">
          <span><el-icon><Reading /></el-icon> 知识讲解</span>
        </div>
      </template>
      <div class="explain-content markdown-body" v-html="renderMarkdown(step.explanation)" />
    </el-card>

    <!-- 关键函数 / 知识点 -->
    <div v-if="(step.functionDocs && step.functionDocs.length) || (step.knowledgePoints && step.knowledgePoints.length)"
         class="info-grid">
      <el-card v-if="step.knowledgePoints && step.knowledgePoints.length" shadow="never" class="info-card">
        <template #header>
          <span class="card-sub-header">
            <el-icon color="#409EFF"><CollectionTag /></el-icon>
            知识点
          </span>
        </template>
        <div class="tag-list">
          <el-tag
            v-for="(kp, i) in step.knowledgePoints"
            :key="i"
            type="info"
            effect="plain"
            size="small"
          >{{ kp }}</el-tag>
        </div>
      </el-card>

      <el-card v-if="step.functionDocs && step.functionDocs.length" shadow="never" class="info-card">
        <template #header>
          <span class="card-sub-header">
            <el-icon color="#67C23A"><Operation /></el-icon>
            关键函数
          </span>
        </template>
        <div class="function-list">
          <div v-for="(fn, i) in step.functionDocs" :key="i" class="function-item">
            <code class="fn-signature">{{ fn.signature }}</code>
            <div class="fn-desc">{{ fn.description }}</div>
          </div>
        </div>
      </el-card>
    </div>

    <!-- 任务卡片 -->
    <el-card shadow="never" class="task-card">
      <template #header>
        <div class="card-header">
          <span><el-icon color="#E6A23C"><EditPen /></el-icon> 当前任务</span>
          <el-tag size="small" type="warning" effect="dark">+{{ step.score }} 分</el-tag>
        </div>
      </template>
      <div class="task-text">{{ step.task }}</div>
    </el-card>

    <!-- 为什么做 -->
    <el-alert
      v-if="step.why"
      :title="step.why"
      type="info"
      :closable="false"
      class="why-alert"
    >
      <template #title>
        <div style="display:flex;align-items:center;gap:6px">
          <el-icon><QuestionFilled /></el-icon>
          <span>为什么做这一步？</span>
        </div>
      </template>
      <div style="margin-top: 6px; line-height: 1.7;">{{ step.why }}</div>
    </el-alert>

    <!-- 操作工具区 -->
    <div class="action-bar">
      <el-button-group>
        <el-button :type="hintsShown >= 1 ? 'warning' : ''" @click="showHint(1)" :disabled="hintsShown < 1 && false">
          <el-icon><QuestionFilled /></el-icon>
          提示
          <span v-if="hintsUsed > 0" class="hint-badge">{{ hintsUsed }}</span>
        </el-button>
        <el-button :type="answerViewed ? 'danger' : ''" @click="onViewAnswer" :disabled="answerViewed">
          <el-icon><View /></el-icon>
          {{ answerViewed ? '已查看答案' : '查看答案' }}
        </el-button>
        <el-button @click="$emit('show-common-errors')">
          <el-icon><Warning /></el-icon>
          常见错误
        </el-button>
      </el-button-group>
    </div>

    <!-- 三级提示展示区 -->
    <transition-group name="hint-list" tag="div" class="hints-list">
      <el-alert
        v-for="(h, idx) in visibleHints"
        :key="`hint-${idx}`"
        :type="idx === 0 ? 'info' : idx === 1 ? 'warning' : 'success'"
        :closable="false"
        :title="`第 ${h.level} 级提示`"
        class="hint-alert"
      >
        <div style="line-height: 1.7;">{{ h.content }}</div>
        <pre v-if="h.code" class="hint-code"><code>{{ h.code }}</code></pre>
      </el-alert>
    </transition-group>

    <!-- 查看答案时展示 -->
    <transition name="fade">
      <el-card v-if="answerViewed && answerData" shadow="never" class="answer-card">
        <template #header>
          <div class="card-header">
            <span><el-icon color="#F56C6C"><View /></el-icon> 参考答案</span>
            <el-button size="small" type="primary" @click="applyAnswer">
              <el-icon><BottomRight /></el-icon>
              应用到编辑器
            </el-button>
          </div>
        </template>
        <pre class="answer-code"><code>{{ answerData.referenceAnswer }}</code></pre>
        <el-alert
          v-if="answerData.explanation"
          type="info"
          :closable="false"
          style="margin-top: 10px"
        >
          <template #title>答案解析</template>
          <div style="line-height: 1.7; margin-top: 6px;" v-html="renderMarkdown(answerData.explanation)" />
        </el-alert>
      </el-card>
    </transition>

    <!-- 常见错误抽屉 -->
    <el-drawer
      v-model="showErrors"
      title="常见错误"
      direction="rtl"
      size="380px"
    >
      <div v-if="step.commonErrors && step.commonErrors.length">
        <el-alert
          v-for="(err, i) in step.commonErrors"
          :key="i"
          :title="err.errorType"
          type="error"
          :closable="false"
          class="common-error-item"
        >
          <div style="margin-top: 6px; line-height: 1.6;">
            <strong>问题：</strong>{{ err.explanation }}
          </div>
          <div style="margin-top: 4px; line-height: 1.6;">
            <strong>建议：</strong>{{ err.suggestion }}
          </div>
        </el-alert>
      </div>
      <el-empty v-else description="本步骤暂无常见错误" :image-size="80" />
    </el-drawer>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { marked } from 'marked'

const props = defineProps({
  step: { type: Object, required: true },
  stepIndex: { type: Number, default: 0 },
  totalSteps: { type: Number, default: 0 },
  hintsUsed: { type: Number, default: 0 },
  answerViewed: { type: Boolean, default: false },
  answerData: { type: Object, default: null },
})
const emit = defineEmits(['show-hint', 'view-answer', 'apply-answer', 'show-common-errors'])

const showErrors = ref(false)

const visibleHints = computed(() => {
  if (!props.step?.hints) return []
  // 总是显示已用过的提示
  return props.step.hints.slice(0, props.hintsUsed)
})

const hintsShown = computed(() => props.hintsUsed)

function showHint(level) {
  emit('show-hint', level)
}

function onViewAnswer() {
  emit('view-answer')
}

function applyAnswer() {
  emit('apply-answer')
}

// 暴露事件给父组件
defineExpose({
  openErrorsDrawer: () => { showErrors.value = true }
})

function renderMarkdown(text) {
  if (!text) return ''
  try {
    return marked.parse(String(text))
  } catch (e) {
    return String(text)
  }
}
</script>

<style scoped>
.instruction-panel {
  padding: 20px;
  overflow-y: auto;
  height: 100%;
  background: #fafbfc;
}

.step-header {
  margin-bottom: 16px;
}

.step-num-tag {
  display: inline-block;
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: #fff;
  font-size: 12px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: 12px;
  margin-bottom: 8px;
}

.step-title {
  font-size: 20px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 10px 0;
  line-height: 1.4;
}

.step-objective {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  color: #606266;
  background: #fff;
  padding: 8px 12px;
  border-radius: 6px;
  border-left: 3px solid #409EFF;
  line-height: 1.6;
}

.explain-card,
.task-card {
  margin-bottom: 14px;
  border-radius: 10px;
  border: 1px solid #ebeef5;
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 14px;
  font-weight: 600;
  color: #303133;
}

.card-header span {
  display: flex;
  align-items: center;
  gap: 6px;
}

.explain-content {
  font-size: 14px;
  line-height: 1.85;
  color: #303133;
}

.explain-content :deep(h2) {
  font-size: 16px;
  margin: 14px 0 8px;
  color: #409EFF;
  border-left: 3px solid #409EFF;
  padding-left: 8px;
}

.explain-content :deep(h3) {
  font-size: 14px;
  margin: 12px 0 6px;
  color: #303133;
}

.explain-content :deep(p) {
  margin: 8px 0;
}

.explain-content :deep(ul),
.explain-content :deep(ol) {
  padding-left: 22px;
  margin: 6px 0;
}

.explain-content :deep(li) {
  margin: 3px 0;
}

.explain-content :deep(code) {
  background: #f0f2f5;
  color: #d63384;
  padding: 1px 6px;
  border-radius: 3px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 13px;
}

.explain-content :deep(strong) {
  color: #1a1a2e;
  font-weight: 600;
}

.info-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 14px;
}

.info-card {
  border-radius: 10px;
  border: 1px solid #ebeef5;
}

.card-sub-header {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 13px;
  font-weight: 600;
  color: #303133;
}

.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.function-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.function-item {
  border-left: 2px solid #67C23A;
  padding-left: 8px;
}

.fn-signature {
  background: #f0f9eb;
  color: #1a1a2e;
  padding: 2px 8px;
  border-radius: 4px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 12px;
  display: inline-block;
  margin-bottom: 4px;
}

.fn-desc {
  font-size: 12px;
  color: #606266;
  line-height: 1.5;
}

.task-card {
  background: linear-gradient(135deg, #fffaf0 0%, #fff 100%);
  border-color: #fde2bf;
}

.task-text {
  font-size: 14px;
  color: #303133;
  line-height: 1.7;
  font-weight: 500;
}

.why-alert {
  margin-bottom: 14px;
}

.action-bar {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 14px 0;
  flex-wrap: wrap;
}

.hint-badge {
  background: #fff;
  color: #E6A23C;
  border-radius: 10px;
  padding: 0 5px;
  font-size: 11px;
  font-weight: 700;
  margin-left: 2px;
}

.hints-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 12px;
}

.hint-alert {
  border-radius: 8px;
}

.hint-code {
  background: #1e1e1e;
  color: #d4d4d4;
  padding: 8px 12px;
  border-radius: 6px;
  margin-top: 6px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 12px;
  overflow-x: auto;
}

.answer-card {
  margin-bottom: 14px;
  border: 1px solid #fbc4c4;
  background: linear-gradient(135deg, #fff5f5 0%, #fff 100%);
  border-radius: 10px;
}

.answer-code {
  background: #1e1e1e;
  color: #d4d4d4;
  padding: 12px;
  border-radius: 6px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 13px;
  line-height: 1.6;
  overflow-x: auto;
  margin: 0;
}

.common-error-item {
  margin-bottom: 10px;
}

.hint-list-enter-active,
.hint-list-leave-active {
  transition: all 0.3s;
}

.hint-list-enter-from,
.hint-list-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

:deep(.markdown-body) {
  font-size: 14px;
}
</style>
