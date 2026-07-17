<template>
  <div class="companion-page">
    <el-row :gutter="20">
      <el-col :span="16">
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header>
            <div class="task-header">
              <div class="page-title"><el-icon><Sunny /></el-icon> {{ isToday ? '今日' : '指定日期' }}学习任务 {{ selectedDateLabel }}</div>
              <div class="date-tools">
                <el-button size="small" plain @click="shiftDate(-1)">前一天</el-button>
                <el-date-picker
                  v-model="selectedDate"
                  type="date"
                  value-format="YYYY-MM-DD"
                  format="YYYY/M/D"
                  :clearable="false"
                  size="small"
                  style="width: 140px"
                  @change="loadTasks"
                />
                <el-button size="small" plain @click="shiftDate(1)">后一天</el-button>
                <el-button size="small" type="primary" plain :disabled="isToday" @click="goToday">今天</el-button>
                <el-button size="small" type="success" plain @click="openOverview">总览</el-button>
              </div>
            </div>
          </template>
          <el-alert
            v-if="insights?.summary"
            type="info"
            :closable="false"
            style="margin-bottom:14px"
            :title="`伴随式学习画像：路径进度 ${insights.summary.overall_progress || 0}% · 已完成测评 ${insights.summary.completed_quiz_count || 0} 次 · 未复习错题 ${insights.summary.unresolved_error_count || 0} 道`"
          />
          <div v-if="tasks?.tasks?.length">
            <div class="task-summary">
              <div>
                <div class="summary-title">{{ selectedDateLabel }} 共 {{ taskTotal }} 项，已完成 {{ completedCount }} 项</div>
                <div class="summary-desc">{{ taskSourceText }}</div>
              </div>
              <el-tag :type="tasks.source === 'path' ? 'primary' : 'warning'" effect="plain">
                {{ tasks.source === 'path' ? `路径第 ${tasks.current_day || 1} 天` : '兜底复习' }}
              </el-tag>
            </div>
            <el-progress :percentage="taskProgress" :status="allTasksDone ? 'success' : ''" style="margin-bottom:12px" />
            <el-alert
              type="info"
              :closable="false"
              style="margin-bottom:12px"
              :title="isToday ? '单独勾选会保存该任务进度；全部完成后，今天的列表会保留为已完成，同时学习路径自动推进到下一天。' : '当前正在查看指定日期任务；勾选和完成全部只会保存这个日期的任务状态。'"
            />
            <div v-for="(task, idx) in tasks.tasks" :key="idx" class="daily-task">
              <div class="task-check">
                <el-checkbox :model-value="task.done" size="large" @change="handleTaskToggle(idx)" />
                <div>
                  <div class="task-topic">{{ task.topic }}</div>
                  <div class="task-info">知识点: {{ task.knowledge }} | 行动: {{ task.action }}</div>
                  <div class="task-info">资源: {{ task.resource }} | 验收: {{ task.check }}</div>
                </div>
              </div>
            </div>
            <el-alert v-if="tasks.study_tips" :title="tasks.study_tips" type="success" :closable="false" style="margin-top:16px" />
            <div style="text-align:center;margin-top:16px">
              <el-button type="primary" :disabled="allTasksDone" @click="handleCompleteAll">
                {{ allTasksDone ? '该日期任务已完成' : '完成该日期所有任务' }}
              </el-button>
            </div>
          </div>
          <el-empty v-else description="暂无每日任务"><el-button type="primary" @click="goToPath">去生成学习路径</el-button></el-empty>
        </el-card>

        <el-card shadow="hover">
          <template #header><div class="page-title"><el-icon><Bell /></el-icon> 导师式学习流程</div></template>
          <el-timeline>
            <el-timeline-item timestamp="学习前" type="primary">回看薄弱点与未复习错题，明确今天只突破一个核心问题</el-timeline-item>
            <el-timeline-item timestamp="学习中" type="warning">遇到概念、公式、代码调试问题，要求 AI 分步讲解并给出依据</el-timeline-item>
            <el-timeline-item timestamp="练习后" type="success">把错题归因到概念混淆、公式遗忘、代码实现或审题偏差</el-timeline-item>
            <el-timeline-item timestamp="复盘时" type="danger">用 3 分钟写下仍不确定的问题，第二天优先处理</el-timeline-item>
          </el-timeline>
          <div style="margin-top:12px">
            <el-switch v-model="reminderOn" active-text="开启学习提醒" inactive-text="关闭提醒" />
            <el-text type="info" size="small" style="margin-left:8px">开启后将在设定时间推送学习提醒</el-text>
          </div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header>学习策略优化</template>
          <el-alert title="个性化策略建议" type="info" :closable="false" description="基于学习路径、测评记录、问答历史和错题本生成。" style="margin-bottom:12px" />
          <div v-if="strategyCards.length">
            <div v-for="(s, i) in strategyCards" :key="i" class="strategy-item">
              <el-icon :color="s.color"><component :is="s.icon" /></el-icon>
              <div>
                <strong>{{ s.title }}</strong>
                <div>{{ s.text }}</div>
                <div class="strategy-action">{{ s.action }}</div>
              </div>
            </div>
          </div>
          <div v-else class="strategy-item" style="color:#909399">
            完成更多测评以获取个性化学习策略建议
          </div>
        </el-card>
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header>错题归因分析</template>
          <div v-if="insights?.error_attribution?.length">
            <div v-for="(e, i) in insights.error_attribution.slice(0, 5)" :key="i" class="error-item">
              <div class="error-line">
                <strong>{{ e.knowledge_tag }}</strong>
                <el-tag size="small" :type="e.reviewed ? 'success' : 'warning'">{{ e.reviewed ? '已复习' : '待复习' }}</el-tag>
              </div>
              <div class="error-reason">{{ e.reason }}</div>
            </div>
          </div>
          <el-empty v-else description="暂无错题归因，完成测评后会自动生成" :image-size="54" />
        </el-card>
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header>可追溯学习资源</template>
          <div v-if="insights?.traceable_resources?.length">
            <div v-for="(r, i) in insights.traceable_resources" :key="i" class="resource-item">
              <div class="resource-title">{{ r.title }}</div>
              <div class="resource-meta">{{ r.source }} · {{ r.matched_knowledge }}</div>
              <div class="resource-summary">{{ r.summary }}</div>
            </div>
          </div>
          <el-empty v-else description="暂无资源匹配，生成学习路径后会推荐" :image-size="54" />
          <el-divider />
          <div v-for="e in insights?.evidence || []" :key="e" class="evidence-line">{{ e }}</div>
        </el-card>
        <el-card shadow="hover">
          <template #header>学伴陪伴模式</template>
          <div class="companion-mode">
            <el-icon :size="40" color="#409EFF"><Cpu /></el-icon>
            <p>沉浸式学习陪伴已就绪</p>
            <el-tag type="success">AI学伴在线</el-tag>
            <div style="margin-top:12px;text-align:left">
              <p v-for="tip in tutorScript" :key="tip" style="font-size:13px;color:#606266">{{ tip }}</p>
            </div>
            <el-button type="primary" style="margin-top:12px" @click="$router.push('/qa')">立即提问</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="overviewVisible" title="学习任务总览" width="900px" :close-on-click-modal="false">
      <div class="overview-toolbar">
        <el-button size="small" plain @click="shiftOverviewRange(-7)">前 7 天</el-button>
        <span class="overview-range">{{ overviewRangeText }}</span>
        <el-button size="small" plain @click="shiftOverviewRange(7)">后 7 天</el-button>
        <el-button size="small" type="primary" plain @click="resetOverviewRange">回到本周</el-button>
      </div>

      <div v-loading="overviewLoading" class="schedule-grid">
        <div
          v-for="day in overviewDays"
          :key="day.date"
          :class="['schedule-day', { active: day.date === selectedDate, today: day.date === today }]"
          @click="selectOverviewDate(day.date)"
        >
          <div class="schedule-head">
            <div>
              <div class="schedule-date">{{ formatMonthDay(day.date) }}</div>
              <div class="schedule-week">{{ weekdayLabel(day.date) }}</div>
            </div>
            <el-tag size="small" :type="day.source === 'path' ? 'primary' : 'warning'" effect="plain">
              {{ day.source === 'path' ? `第${day.current_day || '-'}天` : '复习' }}
            </el-tag>
          </div>
          <el-progress :percentage="day.progress" :show-text="false" :status="day.progress >= 100 ? 'success' : ''" />
          <div class="schedule-meta">{{ day.done_count }}/{{ day.task_count }} 已完成</div>
          <div class="schedule-tasks">
            <div v-for="task in day.tasks.slice(0, 3)" :key="task.topic" class="schedule-task">
              <span :class="{ done: task.done }">{{ task.topic }}</span>
            </div>
            <div v-if="day.tasks.length > 3" class="schedule-more">还有 {{ day.tasks.length - 3 }} 项</div>
          </div>
        </div>
      </div>

      <template #footer>
        <el-button @click="overviewVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useLearningStore } from '../stores/learning'
import { getStats } from '../api/analytics'
import { ElMessage } from 'element-plus'

const router = useRouter()
const store = useLearningStore()
const tasks = ref(null)
const reminderOn = ref(true)
const today = formatDateValue(new Date())
const selectedDate = ref(today)
const strategies = ref([])
const insights = ref(null)
const overviewVisible = ref(false)
const overviewLoading = ref(false)
const overviewStart = ref(today)
const overviewDays = ref([])

function enrichTasks(data) {
  if (!data) return data
  if (data.tasks) {
    data.tasks = data.tasks.map(t => ({ ...t, done: Boolean(t.done) }))
    data.completed = data.tasks.length > 0 && data.tasks.every(t => t.done)
  }
  return data
}

onMounted(async () => {
  await loadTasks()
  try {
    const stats = await getStats()
    generateStrategies(stats)
  } catch(e) {}
  try {
    insights.value = await store.fetchCompanionInsights()
  } catch(e) {}
})

function formatDateValue(date) {
  const y = date.getFullYear()
  const m = String(date.getMonth() + 1).padStart(2, '0')
  const d = String(date.getDate()).padStart(2, '0')
  return `${y}-${m}-${d}`
}

function parseDateValue(value) {
  const [year, month, day] = String(value).split('-').map(Number)
  return new Date(year, month - 1, day)
}

function addDays(value, offset) {
  const date = parseDateValue(value)
  date.setDate(date.getDate() + offset)
  return formatDateValue(date)
}

async function loadTasks() {
  try {
    tasks.value = enrichTasks(await store.fetchTasks(selectedDate.value))
  } catch(e) {
    ElMessage.error('获取学习任务失败')
  }
}

function shiftDate(offset) {
  const date = parseDateValue(selectedDate.value)
  date.setDate(date.getDate() + offset)
  selectedDate.value = formatDateValue(date)
  loadTasks()
}

function goToday() {
  selectedDate.value = today
  loadTasks()
}

function startOfWeek(value) {
  const date = parseDateValue(value)
  const day = date.getDay() || 7
  date.setDate(date.getDate() - day + 1)
  return formatDateValue(date)
}

async function openOverview() {
  overviewVisible.value = true
  overviewStart.value = startOfWeek(selectedDate.value)
  await loadOverview()
}

async function loadOverview() {
  overviewLoading.value = true
  try {
    const dates = Array.from({ length: 14 }, (_, i) => addDays(overviewStart.value, i))
    const rows = await Promise.all(dates.map(async date => {
      const data = enrichTasks(await store.fetchTasks(date))
      const list = data?.tasks || []
      const doneCount = list.filter(task => task.done).length
      return {
        date,
        tasks: list,
        source: data?.source,
        current_day: data?.current_day,
        task_count: list.length,
        done_count: doneCount,
        progress: list.length ? Math.round((doneCount / list.length) * 100) : 0
      }
    }))
    overviewDays.value = rows
  } catch(e) {
    ElMessage.error('加载任务总览失败')
  } finally {
    overviewLoading.value = false
  }
}

async function shiftOverviewRange(offset) {
  overviewStart.value = addDays(overviewStart.value, offset)
  await loadOverview()
}

async function resetOverviewRange() {
  overviewStart.value = startOfWeek(today)
  await loadOverview()
}

function selectOverviewDate(date) {
  selectedDate.value = date
  overviewVisible.value = false
  loadTasks()
}

function formatMonthDay(value) {
  const date = parseDateValue(value)
  return `${date.getMonth() + 1}/${date.getDate()}`
}

function weekdayLabel(value) {
  return ['周日', '周一', '周二', '周三', '周四', '周五', '周六'][parseDateValue(value).getDay()]
}

const isToday = computed(() => selectedDate.value === today)

const selectedDateLabel = computed(() => {
  const date = parseDateValue(selectedDate.value)
  return date.toLocaleDateString('zh-CN')
})

const overviewRangeText = computed(() => {
  const end = addDays(overviewStart.value, 13)
  return `${parseDateValue(overviewStart.value).toLocaleDateString('zh-CN')} - ${parseDateValue(end).toLocaleDateString('zh-CN')}`
})

const strategyCards = computed(() => {
  const serverStrategies = (insights.value?.strategies || []).map(item => ({
    icon: item.type === 'error_attribution' ? 'Warning' : item.type === 'next_step' ? 'Guide' : 'DataAnalysis',
    color: item.type === 'error_attribution' ? '#E6A23C' : '#409EFF',
    title: item.title,
    text: item.text,
    action: item.action
  }))
  if (serverStrategies.length) return serverStrategies
  return strategies.value.map(s => ({ ...s, title: '学习策略', action: '按建议完成一次学习-练习-复盘闭环。' }))
})

const tutorScript = computed(() => insights.value?.tutor_script || [
  '学习中遇到疑问时，切换到智能答疑页面提问。',
  '学完一个知识点后，让 AI 帮你抽查巩固。',
  '容易遗忘的内容，加入错题本和每日复盘。'
])

const allTasksDone = computed(() => {
  const list = tasks.value?.tasks || []
  return list.length > 0 && list.every(task => task.done)
})

const taskTotal = computed(() => tasks.value?.tasks?.length || 0)

const completedCount = computed(() => {
  const list = tasks.value?.tasks || []
  return list.filter(task => task.done).length
})

const taskProgress = computed(() => {
  if (!taskTotal.value) return 0
  return Math.round((completedCount.value / taskTotal.value) * 100)
})

const taskSourceText = computed(() => {
  if (tasks.value?.source_text) return tasks.value.source_text
  if (tasks.value?.source === 'path') return '来自当前个性化学习路径'
  return '没有匹配到路径任务时，系统会生成 3 项兜底复习任务'
})

function generateStrategies(stats) {
  const items = []
  const correctRate = parseFloat(stats.avg_correct_rate) || 0
  const totalQuestions = stats.total_questions || 0
  const studyDays = stats.study_days || stats.total_study_duration || 0
  const errorCount = stats.error_count || 0

  if (errorCount > 3) {
    items.push({ icon: 'Warning', color: '#E6A23C', text: `错题数${errorCount}道，建议错题重做而非仅看解析` })
  }
  if (correctRate < 60 && totalQuestions > 5) {
    items.push({ icon: 'DataAnalysis', color: '#409EFF', text: `正确率${correctRate}%，建议采用间隔重复法巩固基础` })
  }
  if (studyDays < 3 && totalQuestions > 0) {
    items.push({ icon: 'Timer', color: '#67C23A', text: `累计学习${studyDays}天，建议保持每周至少学习5天` })
  }
  if (correctRate >= 80 && totalQuestions > 10) {
    items.push({ icon: 'Star', color: '#409EFF', text: '正确率优秀，可适当加速理论模块，挑战高阶内容' })
  }
  if (totalQuestions === 0) {
    items.push({ icon: 'EditPen', color: '#409EFF', text: '还没有做题记录，建议先完成一次学情自测测评' })
  }
  if (!items.length) {
    items.push({ icon: 'Star', color: '#67C23A', text: '学习状态良好，继续保持当前节奏！' })
  }
  strategies.value = items
}

async function handleTaskToggle(idx) {
  try {
    const task = tasks.value?.tasks?.[idx]
    if (!task) return
    const nextDone = !task.done
    task.done = nextDone
    await store.finishTask(selectedDate.value, nextDone ? 1 : 0, idx)
    tasks.value = enrichTasks(await store.fetchTasks(selectedDate.value))
    ElMessage.success(nextDone ? '该任务已完成！' : '已取消该任务完成状态')
  } catch(e) { ElMessage.error('操作失败') }
}

async function handleCompleteAll() {
  try {
    await store.finishTask(selectedDate.value)
    tasks.value = enrichTasks(await store.fetchTasks(selectedDate.value))
    ElMessage.success('该日期任务全部完成！继续保持！')
  } catch(e) { ElMessage.error('操作失败') }
}

function goToPath() { router.push('/learning-path') }
</script>

<style scoped>
.page-title { display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: bold; }
.task-header { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
.date-tools { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.overview-toolbar { display: flex; align-items: center; justify-content: center; gap: 12px; margin-bottom: 16px; flex-wrap: wrap; }
.overview-range { font-size: 13px; color: #606266; min-width: 210px; text-align: center; }
.schedule-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 12px; min-height: 260px; }
.schedule-day { min-height: 190px; border: 1px solid #e4e7ed; border-radius: 8px; padding: 12px; cursor: pointer; background: #fff; transition: border-color .2s, box-shadow .2s, background .2s; }
.schedule-day:hover { border-color: #409EFF; box-shadow: 0 6px 18px rgba(64, 158, 255, .12); }
.schedule-day.active { border-color: #409EFF; background: #f7faff; }
.schedule-day.today { box-shadow: inset 0 0 0 2px #67C23A22; }
.schedule-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 10px; }
.schedule-date { font-size: 16px; font-weight: 700; color: #303133; }
.schedule-week { font-size: 12px; color: #909399; margin-top: 2px; }
.schedule-meta { margin: 8px 0; font-size: 12px; color: #606266; }
.schedule-tasks { display: grid; gap: 6px; }
.schedule-task { font-size: 12px; color: #606266; line-height: 1.35; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.schedule-task .done { color: #67C23A; text-decoration: line-through; }
.schedule-more { font-size: 12px; color: #909399; }
.daily-task { padding: 16px; border-bottom: 1px solid #f0f0f0; }
.task-summary { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 12px 14px; margin-bottom: 10px; background: #f7faff; border: 1px solid #d9ecff; border-radius: 8px; }
.summary-title { font-size: 14px; font-weight: 600; color: #303133; }
.summary-desc { font-size: 12px; color: #606266; margin-top: 4px; }
.task-check { display: flex; align-items: flex-start; gap: 12px; }
.task-topic { font-size: 15px; font-weight: 500; color: #303133; margin-bottom: 4px; }
.task-info { font-size: 13px; color: #909399; }
.strategy-item { padding: 10px 0; font-size: 13px; color: #606266; display: flex; align-items: flex-start; gap: 8px; border-bottom: 1px solid #f5f5f5; line-height: 1.55; }
.strategy-action { margin-top: 4px; color: #409EFF; }
.error-item, .resource-item { padding: 10px 0; border-bottom: 1px solid #f5f5f5; }
.error-line { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 13px; }
.error-reason, .resource-summary, .evidence-line { font-size: 12px; color: #606266; line-height: 1.55; margin-top: 4px; }
.resource-title { font-size: 13px; font-weight: 600; color: #303133; }
.resource-meta { font-size: 12px; color: #909399; margin-top: 3px; }
.companion-mode { text-align: center; padding: 16px 0; }
.companion-mode p { margin: 8px 0; color: #606266; }
</style>
