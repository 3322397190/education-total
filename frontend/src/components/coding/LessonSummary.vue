<template>
  <div class="lesson-summary">
    <el-result icon="success" title="🎉 恭喜！你已完成本课程">
      <template #sub-title>
        <div class="summary-meta">
          <span><el-icon><Trophy /></el-icon> 总分：{{ totalScore }} / {{ maxTotalScore }}</span>
          <span><el-icon><Clock /></el-icon> 用时：{{ formatDuration(elapsedSeconds) }}</span>
          <span><el-icon><Loading /></el-icon> 运行次数：{{ runCount }}</span>
        </div>
      </template>
    </el-result>

    <el-row :gutter="16" class="metric-row">
      <el-col :span="6">
        <el-card shadow="never" class="metric-card">
          <div class="metric-label">通过步骤</div>
          <div class="metric-value">{{ passedSteps }} / {{ totalSteps }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="never" class="metric-card">
          <div class="metric-label">运行次数</div>
          <div class="metric-value">{{ runCount }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="never" class="metric-card">
          <div class="metric-label">使用提示</div>
          <div class="metric-value">{{ totalHintsUsed }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="never" class="metric-card">
          <div class="metric-label">查看答案</div>
          <div class="metric-value">{{ answerViewedCount }}</div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 掌握知识 -->
    <el-card shadow="never" class="section-card">
      <template #header>
        <span class="section-title">
          <el-icon color="#67C23A"><CircleCheck /></el-icon>
          掌握的知识点
        </span>
      </template>
      <div class="tag-list">
        <el-tag
          v-for="(k, i) in masteredKnowledge"
          :key="i"
          type="success"
          effect="plain"
          size="default"
        >{{ k }}</el-tag>
      </div>
    </el-card>

    <!-- 使用函数 -->
    <el-card v-if="usedFunctions.length" shadow="never" class="section-card">
      <template #header>
        <span class="section-title">
          <el-icon color="#409EFF"><Operation /></el-icon>
          使用过的关键函数
        </span>
      </template>
      <div class="tag-list">
        <el-tag
          v-for="(fn, i) in usedFunctions"
          :key="i"
          type="primary"
          effect="plain"
        >{{ fn }}</el-tag>
      </div>
    </el-card>

    <!-- 最常见错误 -->
    <el-card v-if="errorTypes.length" shadow="never" class="section-card">
      <template #header>
        <span class="section-title">
          <el-icon color="#E6A23C"><Warning /></el-icon>
          最常见错误（建议复习）
        </span>
      </template>
      <ul class="error-list">
        <li v-for="(err, i) in errorTypes" :key="i">
          <el-tag size="small" type="warning" effect="plain">{{ err.type }}</el-tag>
          <span style="margin-left: 8px;">{{ err.message }}</span>
          <span class="error-count">出现 {{ err.count }} 次</span>
        </li>
      </ul>
    </el-card>

    <!-- 最终指标（如准确率） -->
    <el-card v-if="finalMetric" shadow="never" class="section-card final-metric">
      <template #header>
        <span class="section-title">
          <el-icon color="#409EFF"><DataAnalysis /></el-icon>
          最终模型表现
        </span>
      </template>
      <div class="big-metric">
        <div class="big-metric-value">{{ finalMetric.value }}</div>
        <div class="big-metric-label">{{ finalMetric.name }}</div>
        <div v-if="finalMetric.description" class="big-metric-desc">{{ finalMetric.description }}</div>
      </div>
    </el-card>

    <!-- 推荐练习 -->
    <el-card v-if="relatedExercises && relatedExercises.length" shadow="never" class="section-card">
      <template #header>
        <span class="section-title">
          <el-icon color="#a18cd1"><Promotion /></el-icon>
          推荐继续练习
        </span>
      </template>
      <div class="related-list">
        <div
          v-for="(ex, i) in relatedExercises"
          :key="i"
          class="related-item"
          @click="$emit('goto-related', ex)"
        >
          <div class="related-title">{{ ex.title }}</div>
          <el-tag size="small" type="info" effect="plain">{{ ex.relation || '同类变式' }}</el-tag>
        </div>
      </div>
    </el-card>

    <div class="summary-actions">
      <el-button @click="$emit('back-to-courses')">
        <el-icon><Back /></el-icon>
        返回课程列表
      </el-button>
      <el-button type="primary" @click="$emit('review')">
        <el-icon><RefreshRight /></el-icon>
        复习本课
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  lesson: { type: Object, required: true },
  stepStatusMap: { type: Object, default: () => ({}) },
  runCount: { type: Number, default: 0 },
  totalHintsUsed: { type: Number, default: 0 },
  answerViewedCount: { type: Number, default: 0 },
  errorTypes: { type: Array, default: () => [] },
  finalMetric: { type: Object, default: null },
  elapsedSeconds: { type: Number, default: 0 },
})

const emit = defineEmits(['back-to-courses', 'review', 'goto-related'])

const totalSteps = computed(() => props.lesson?.steps?.length || 0)
const passedSteps = computed(() => Object.values(props.stepStatusMap).filter(s => s.passed).length)
const totalScore = computed(() => {
  return (props.lesson?.steps || []).reduce((sum, s, i) => {
    const status = props.stepStatusMap[s.id]
    if (status?.passed) return sum + (s.score || 0)
    // 查看过答案的步骤按 50% 计分
    if (status?.answerViewed) return sum + Math.floor((s.score || 0) * 0.5)
    return sum
  }, 0)
})
const maxTotalScore = computed(() => {
  return (props.lesson?.steps || []).reduce((s, st) => s + (st.score || 0), 0)
})

const masteredKnowledge = computed(() => {
  const set = new Set()
  ;(props.lesson?.steps || []).forEach(s => {
    const status = props.stepStatusMap[s.id]
    if (status?.passed) {
      (s.knowledgePoints || []).forEach(kp => set.add(kp))
    }
  })
  return Array.from(set)
})

const usedFunctions = computed(() => {
  const set = new Set()
  ;(props.lesson?.steps || []).forEach(s => {
    const status = props.stepStatusMap[s.id]
    if (status?.passed) {
      (s.functionDocs || []).forEach(fn => set.add(fn.name))
    }
  })
  return Array.from(set)
})

const relatedExercises = computed(() => {
  return props.lesson?.relatedExercises || []
})

function formatDuration(sec) {
  if (!sec) return '0 分钟'
  const minutes = Math.floor(sec / 60)
  const seconds = sec % 60
  if (minutes === 0) return `${seconds} 秒`
  if (seconds === 0) return `${minutes} 分钟`
  return `${minutes} 分 ${seconds} 秒`
}
</script>

<style scoped>
.lesson-summary {
  padding: 20px;
  background: #fafbfc;
  min-height: 100%;
  overflow-y: auto;
}

.summary-meta {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 24px;
  font-size: 14px;
  color: #606266;
  flex-wrap: wrap;
}

.summary-meta span {
  display: flex;
  align-items: center;
  gap: 4px;
}

.metric-row {
  margin: 20px 0;
}

.metric-card {
  text-align: center;
  border-radius: 10px;
}

.metric-label {
  font-size: 12px;
  color: #909399;
  margin-bottom: 4px;
}

.metric-value {
  font-size: 22px;
  font-weight: 700;
  color: #303133;
}

.section-card {
  margin-bottom: 14px;
  border-radius: 10px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  font-weight: 600;
  color: #303133;
}

.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.error-list {
  list-style: none;
  margin: 0;
  padding: 0;
}

.error-list li {
  padding: 8px 0;
  border-bottom: 1px dashed #e4e7ed;
  font-size: 13px;
  display: flex;
  align-items: center;
}

.error-list li:last-child {
  border-bottom: none;
}

.error-count {
  margin-left: auto;
  font-size: 12px;
  color: #909399;
}

.final-metric .big-metric {
  text-align: center;
  padding: 20px 0;
}

.big-metric-value {
  font-size: 48px;
  font-weight: 800;
  background: linear-gradient(135deg, #667eea, #764ba2);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1.2;
}

.big-metric-label {
  font-size: 14px;
  color: #606266;
  margin-top: 8px;
}

.big-metric-desc {
  margin-top: 6px;
  font-size: 13px;
  color: #909399;
  line-height: 1.6;
  max-width: 480px;
  margin-left: auto;
  margin-right: auto;
}

.related-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.related-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: #f5f7fa;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.18s;
}

.related-item:hover {
  background: #ecf5ff;
}

.related-title {
  font-size: 13px;
  color: #303133;
  font-weight: 500;
}

.summary-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 24px;
}
</style>
