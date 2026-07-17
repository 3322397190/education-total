<template>
  <div class="step-sidebar">
    <!-- 课程标题 -->
    <div class="lesson-summary">
      <div class="lesson-cover" :style="coverStyle">
        <div class="lesson-cover-text">{{ category || '编程实训' }}</div>
      </div>
      <div class="lesson-title">{{ title }}</div>
      <div class="lesson-meta">
        <el-tag size="small" :type="difficultyTagType" effect="plain">{{ difficultyText }}</el-tag>
        <span class="lesson-time"><el-icon><Clock /></el-icon> {{ estimatedMinutes }} 分钟</span>
      </div>
      <el-progress
        :percentage="progressPct"
        :stroke-width="6"
        :show-text="false"
        color="#67C23A"
        class="lesson-progress"
      />
      <div class="lesson-progress-text">{{ passedCount }} / {{ totalCount }} 步已完成</div>
    </div>

    <el-divider style="margin: 14px 0" />

    <!-- 步骤列表 -->
    <div class="steps-header">
      <span>学习步骤</span>
      <el-button text size="small" @click="$emit('reset-all')" v-if="passedCount > 0">
        <el-icon><RefreshRight /></el-icon>
        重置
      </el-button>
    </div>

    <el-scrollbar class="step-list-scroll">
      <ul class="step-list">
        <li
          v-for="(s, idx) in steps"
          :key="s.id"
          :class="['step-item', `step-${stepStatus(s.id)}`, {
            'is-active': currentStepId === s.id,
            'is-locked': isStepLocked(s, idx),
          }]"
          @click="onStepClick(s, idx)"
        >
          <div class="step-marker">
            <el-icon v-if="stepStatus(s.id) === 'completed'" :size="14" color="#67C23A">
              <CircleCheckFilled />
            </el-icon>
            <el-icon v-else-if="stepStatus(s.id) === 'error'" :size="14" color="#F56C6C">
              <CircleCloseFilled />
            </el-icon>
            <el-icon v-else-if="isStepLocked(s, idx)" :size="13" color="#C0C4CC">
              <Lock />
            </el-icon>
            <span v-else class="step-index">{{ idx + 1 }}</span>
          </div>
          <div class="step-info">
            <div class="step-title">{{ s.title }}</div>
            <div class="step-sub">
              <el-tag
                v-if="stepStatus(s.id) === 'completed'"
                size="small"
                type="success"
                effect="dark"
              >已完成</el-tag>
              <el-tag
                v-else-if="stepStatus(s.id) === 'error'"
                size="small"
                type="danger"
                effect="dark"
              >有错误</el-tag>
              <el-tag
                v-else-if="stepStatus(s.id) === 'in_progress'"
                size="small"
                type="warning"
                effect="dark"
              >进行中</el-tag>
              <el-tag
                v-else-if="isStepLocked(s, idx)"
                size="small"
                type="info"
                effect="plain"
              >未解锁</el-tag>
              <span v-else class="step-score">+{{ s.score }} 分</span>
            </div>
          </div>
        </li>
        <!-- 最终挑战 -->
        <li
          v-if="finalChallenge"
          :class="['step-item', 'final-step', {
            'is-active': currentStepId === 'final-challenge',
            'is-locked': !canAccessFinal,
          }]"
          @click="onFinalClick"
        >
          <div class="step-marker final-marker">
            <el-icon :size="14"><Trophy /></el-icon>
          </div>
          <div class="step-info">
            <div class="step-title">最终挑战</div>
            <div class="step-sub">+{{ finalChallenge.score || 30 }} 分</div>
          </div>
        </li>
      </ul>
    </el-scrollbar>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  title: String,
  description: String,
  category: String,
  difficulty: { type: String, default: 'beginner' },
  estimatedMinutes: { type: Number, default: 30 },
  steps: { type: Array, default: () => [] },
  stepStatusMap: { type: Object, default: () => ({}) },
  currentStepId: { type: String, default: '' },
  finalChallenge: Object,
  canAccessFinal: { type: Boolean, default: false },
  mode: { type: String, default: 'guided' },
})
const emit = defineEmits(['step-click', 'final-click', 'reset-all'])

const totalCount = computed(() => props.steps.length)
const passedCount = computed(() => {
  return Object.values(props.stepStatusMap).filter(s => s.passed).length
})
const progressPct = computed(() => {
  if (totalCount.value === 0) return 0
  return Math.round(passedCount.value / totalCount.value * 100)
})

const difficultyText = computed(() => {
  return { beginner: '入门', intermediate: '进阶', advanced: '高阶' }[props.difficulty] || '入门'
})
const difficultyTagType = computed(() => {
  return { beginner: 'success', intermediate: 'warning', advanced: 'danger' }[props.difficulty] || 'success'
})

const coverStyle = computed(() => {
  const colors = {
    '分类算法': ['#667eea', '#764ba2'],
    '回归算法': ['#f093fb', '#f5576c'],
    '聚类算法': ['#4facfe', '#00f2fe'],
    '关联规则': ['#43e97b', '#38f9d7'],
    '数据基础': ['#fa709a', '#fee140'],
    '数据分析': ['#a18cd1', '#fbc2eb'],
    '模型评估': ['#fbc2eb', '#a6c1ee'],
  }
  const [c1, c2] = colors[props.category] || ['#667eea', '#764ba2']
  return { background: `linear-gradient(135deg, ${c1}, ${c2})` }
})

function stepStatus(stepId) {
  const s = props.stepStatusMap[stepId]
  if (!s) return 'pending'
  if (s.passed) return 'completed'
  if (s.attempts > 0) return 'in_progress'
  return 'pending'
}

function isStepLocked(step, idx) {
  // 引导模式：上一步未完成则锁
  if (props.mode !== 'guided') return false
  if (idx === 0) return false
  const prev = props.steps[idx - 1]
  if (!prev) return false
  return !props.stepStatusMap[prev.id]?.passed
}

function onStepClick(step, idx) {
  if (isStepLocked(step, idx)) {
    return
  }
  emit('step-click', step)
}

function onFinalClick() {
  if (!props.canAccessFinal) return
  emit('final-click')
}
</script>

<style scoped>
.step-sidebar {
  height: 100%;
  display: flex;
  flex-direction: column;
  background: #fff;
  border-right: 1px solid #e4e7ed;
}

.lesson-summary {
  padding: 16px;
}

.lesson-cover {
  height: 64px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 10px;
  color: #fff;
  font-weight: 600;
  font-size: 14px;
  letter-spacing: 1px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.lesson-cover-text {
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.15);
}

.lesson-title {
  font-size: 15px;
  font-weight: 600;
  color: #303133;
  line-height: 1.5;
  margin-bottom: 6px;
}

.lesson-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}

.lesson-time {
  display: flex;
  align-items: center;
  gap: 3px;
}

.lesson-progress {
  margin-top: 8px;
}

.lesson-progress-text {
  font-size: 12px;
  color: #67C23A;
  text-align: right;
  margin-top: 4px;
}

.steps-header {
  padding: 0 16px 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 13px;
  font-weight: 600;
  color: #606266;
}

.step-list-scroll {
  flex: 1;
  min-height: 0;
}

.step-list {
  list-style: none;
  margin: 0;
  padding: 4px 10px 16px;
}

.step-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 8px;
  border-radius: 8px;
  cursor: pointer;
  margin-bottom: 4px;
  transition: background 0.18s, transform 0.18s;
  position: relative;
}

.step-item:hover:not(.is-locked) {
  background: #f5f7fa;
}

.step-item.is-active {
  background: #ecf5ff;
  border-left: 3px solid #409EFF;
  padding-left: 5px;
}

.step-item.is-locked {
  cursor: not-allowed;
  opacity: 0.55;
}

.step-marker {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 600;
  color: #fff;
  background: #c0c4cc;
  flex-shrink: 0;
  margin-top: 1px;
}

.step-item.step-completed .step-marker {
  background: #67C23A;
}

.step-item.step-error .step-marker {
  background: #F56C6C;
}

.step-item.step-in_progress .step-marker {
  background: #E6A23C;
}

.step-index {
  font-size: 12px;
}

.step-info {
  flex: 1;
  min-width: 0;
}

.step-title {
  font-size: 13px;
  font-weight: 500;
  color: #303133;
  line-height: 1.5;
  word-break: break-all;
}

.step-sub {
  margin-top: 3px;
  display: flex;
  align-items: center;
  gap: 4px;
}

.step-score {
  font-size: 11px;
  color: #909399;
}

.final-step .step-marker {
  background: linear-gradient(135deg, #fbc2eb, #a18cd1);
}

.final-step.is-active {
  background: linear-gradient(135deg, #fff5fb, #f0ebff);
  border-left-color: #a18cd1;
}

.final-step.is-locked {
  opacity: 0.55;
  cursor: not-allowed;
}
</style>
