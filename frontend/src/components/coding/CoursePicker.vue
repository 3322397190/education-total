<template>
  <div class="course-picker">
    <div class="picker-header">
      <h2>开始你的代码实训之旅</h2>
      <p class="picker-subtitle">共有 {{ modules.length }} 个实战模块等你解锁，请选择一个开始练习</p>
    </div>

    <!-- 选择器 + 预览 左右布局 -->
    <div class="picker-body">
      <div class="selector-col">
        <div class="module-selector">
          <span class="selector-label">选择模块：</span>
          <el-select
            v-model="selectedModuleId"
            placeholder="请选择模块 M1-M15"
            clearable
            size="large"
            style="width: 100%"
            @visible-change="onDropdownVisibleChange"
          >
            <el-option
              v-for="m in modules"
              :key="m.id"
              :label="`M${m.order} ${m.title_zh}`"
              :value="m.id"
            >
              <div
                class="option-item"
                @mouseenter="hoveredModule = m"
                @mouseleave="hoveredModule = null"
              >
                M{{ m.order }} {{ m.title_zh }}
              </div>
            </el-option>
          </el-select>
        </div>

        <p class="selector-tip">鼠标悬停选项，右侧即可预览该模块的代码实训板块</p>
      </div>

    <div class="preview-col">
      <!-- 悬停：显示模块 + 对应板块列表 -->
      <div v-if="hoveredModule" class="hover-preview" key="hover">
        <div class="hover-header">
          <div class="hover-cover" :style="getCoverStyle(hoveredModule.order)">
            <el-icon :size="28"><component :is="getIcon(hoveredModule.order)" /></el-icon>
            <span class="hover-module-code">M{{ String(hoveredModule.order || 0).padStart(2, '0') }}</span>
          </div>
          <div class="hover-summary">
            <h3 class="hover-title">{{ hoveredModule.title_zh }}</h3>
            <p class="hover-desc">{{ hoveredModule.description }}</p>
            <div class="hover-meta">
              <el-tag size="small" :type="getDifficultyType(hoveredModule.difficulty)">
                {{ getDifficultyText(hoveredModule.difficulty) }}
              </el-tag>
              <el-tag size="small" type="info">{{ hoveredModuleLessons.length }} 个实训</el-tag>
              <el-tag size="small" type="warning">{{ hoveredModule.estimated_hours || '?' }}h</el-tag>
            </div>
          </div>
        </div>

        <h4 class="hover-section-title">📚 该模块包含的实训板块</h4>
        <div v-if="hoveredModuleLessons.length" class="hover-lesson-list">
          <div
            v-for="lesson in hoveredModuleLessons"
            :key="lesson.id"
            class="hover-lesson"
            @click="onSelect(lesson)"
          >
            <span class="hover-lesson-title">{{ lesson.title }}</span>
            <div class="hover-lesson-meta">
              <el-tag size="small" :type="getDifficultyType(lesson.difficulty)" effect="plain">
                {{ getDifficultyText(lesson.difficulty) }}
              </el-tag>
              <span class="hover-lesson-time">
                <el-icon><Clock /></el-icon>
                {{ lesson.estimatedMinutes || 30 }} 分钟
              </span>
            </div>
          </div>
        </div>
        <el-empty v-else description="该模块暂无代码实训板块" :image-size="60" />

        <el-button type="primary" class="hover-enter" @click="selectedModuleId = hoveredModule.id">
          进入此模块 →
        </el-button>
      </div>

      <!-- 已选模块：显示该模块的实训板块 -->
      <div v-else-if="selectedModule" class="selected-preview" key="selected">
        <div class="hover-header">
          <div class="hover-cover" :style="getCoverStyle(selectedModule.order)">
            <el-icon :size="28"><component :is="getIcon(selectedModule.order)" /></el-icon>
            <span class="hover-module-code">M{{ String(selectedModule.order || 0).padStart(2, '0') }}</span>
          </div>
          <div class="hover-summary">
            <h3 class="hover-title">{{ selectedModule.title_zh }}</h3>
            <p class="hover-desc">{{ selectedModule.description }}</p>
            <div class="hover-meta">
              <el-tag size="small" :type="getDifficultyType(selectedModule.difficulty)">
                {{ getDifficultyText(selectedModule.difficulty) }}
              </el-tag>
              <el-tag size="small" type="info">{{ selectedModuleLessons.length }} 个实训</el-tag>
              <el-tag size="small" type="warning">{{ selectedModule.estimated_hours || '?' }}h</el-tag>
            </div>
          </div>
        </div>

        <h4 class="hover-section-title">📚 该模块包含的实训板块</h4>
        <div v-if="selectedModuleLessons.length" class="hover-lesson-list">
          <div
            v-for="lesson in selectedModuleLessons"
            :key="lesson.id"
            class="hover-lesson"
            @click="onSelect(lesson)"
          >
            <span class="hover-lesson-title">{{ lesson.title }}</span>
            <div class="hover-lesson-meta">
              <el-tag size="small" :type="getDifficultyType(lesson.difficulty)" effect="plain">
                {{ getDifficultyText(lesson.difficulty) }}
              </el-tag>
              <span class="hover-lesson-time">
                <el-icon><Clock /></el-icon>
                {{ lesson.estimatedMinutes || 30 }} 分钟
              </span>
            </div>
          </div>
        </div>
        <el-empty v-else description="该模块暂无代码实训板块" :image-size="60" />
      </div>

      <!-- 默认：推荐 + 最近学习 -->
      <div v-else class="default-preview" key="default">
        <div class="empty-section">
          <h3 class="empty-section-title">
            <span class="section-icon">🔥</span> 推荐模块
          </h3>
          <div class="recommend-list">
            <div
              v-for="rm in recommendedModules"
              :key="rm.id"
              class="recommend-card"
              @click="selectedModuleId = rm.id"
            >
              <div class="recommend-cover" :style="getCoverStyle(rm.order)">
                <el-icon :size="22"><component :is="getIcon(rm.order)" /></el-icon>
              </div>
              <div class="recommend-info">
                <div class="recommend-tag">{{ recommendTags[rm.order] || '推荐' }}</div>
                <div class="recommend-title">M{{ rm.order }} {{ rm.title_zh }}</div>
                <div class="recommend-meta">
                  <el-tag size="small" :type="getDifficultyType(rm.difficulty)">
                    {{ getDifficultyText(rm.difficulty) }}
                  </el-tag>
                  <span class="recommend-count">{{ rm.lesson_count || '?' }} 节课</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-if="recentLessons.length" class="empty-section">
          <h3 class="empty-section-title">
            <span class="section-icon">📝</span> 继续学习
          </h3>
          <div class="recent-list">
            <div
              v-for="rl in recentLessons"
              :key="rl.id"
              class="recent-item"
              @click="onSelectRecent(rl)"
            >
              <span class="recent-badge">M{{ rl.moduleOrder || '?' }}</span>
              <div class="recent-info">
                <span class="recent-module">{{ rl.moduleTitle }}</span>
                <span class="recent-title">{{ rl.title }}</span>
              </div>
              <span class="recent-time">{{ formatRecentTime(rl.lastAccess) }}</span>
            </div>
          </div>
        </div>

        <el-empty v-if="!recommendedModules.length && !recentLessons.length" description="加载中…" />
      </div>
    </div>

    </div>

    <!-- 已选模块：课程卡片区 -->
  </div>
</template>


<script setup>
import { ref, computed, onMounted } from 'vue'
import { listCodingLessons } from '../../api/coding'
import { getKnowledgeModules } from '../../api/resource'

const RECENT_STORAGE_KEY = 'recent_coding_lessons'
const MAX_RECENT = 5

const emit = defineEmits(['select'])

const loading = ref(false)
const modules = ref([])
const lessons = ref([])
const selectedModuleId = ref('')
const hoveredModule = ref(null)

const recommendTags = {
  2: '新手推荐',
  5: '进阶必选',
  7: '核心流程',
  11: '核心算法',
  15: '实战落地',
}

const selectedModule = computed(() =>
  modules.value.find(m => m.id === selectedModuleId.value)
)

// 推荐模块：M2/M5/M7/M11/M15
const recommendedModules = computed(() => {
  const targetOrders = [2, 5, 7, 11, 15]
  return modules.value.filter(m => targetOrders.includes(m.order))
})

const selectedModuleLessons = computed(() => {
  if (!selectedModule.value) return []
  return lessons.value.filter(l => l.moduleId === selectedModule.value.id)
})

// 悬停模块对应的代码实训课程
const hoveredModuleLessons = computed(() => {
  if (!hoveredModule.value) return []
  return lessons.value.filter(l => l.moduleId === hoveredModule.value.id)
})

// 最近学习记录
const recentLessons = ref([])

function loadRecentLessons() {
  try {
    const raw = localStorage.getItem(RECENT_STORAGE_KEY)
    recentLessons.value = raw ? JSON.parse(raw) : []
  } catch {
    recentLessons.value = []
  }
}

function saveRecentLesson(lesson) {
  const entry = {
    id: lesson.lessonId || lesson.id,
    realId: lesson.lessonId || lesson.id,
    title: lesson.title,
    moduleOrder: lesson.moduleOrder,
    moduleTitle: lesson.moduleTitle,
    lastAccess: new Date().toISOString(),
  }
  const list = recentLessons.value.filter(l => l.id !== entry.id)
  list.unshift(entry)
  recentLessons.value = list.slice(0, MAX_RECENT)
  localStorage.setItem(RECENT_STORAGE_KEY, JSON.stringify(recentLessons.value))
}

function formatRecentTime(iso) {
  if (!iso) return ''
  const d = new Date(iso)
  const now = new Date()
  const diffMs = now - d
  const diffMin = Math.floor(diffMs / 60000)
  if (diffMin < 1) return '刚刚'
  if (diffMin < 60) return `${diffMin} 分钟前`
  const diffHour = Math.floor(diffMin / 60)
  if (diffHour < 24) return `${diffHour} 小时前`
  const diffDay = Math.floor(diffHour / 24)
  if (diffDay < 7) return `${diffDay} 天前`
  return d.toLocaleDateString('zh-CN')
}

function onSelectRecent(rl) {
  const matched = modules.value.find(m => m.order === rl.moduleOrder)
  if (matched) {
    selectedModuleId.value = matched.id
  }
  emit('select', { ...rl, realId: rl.realId || rl.id })
}

function onDropdownVisibleChange(visible) {
  if (!visible) {
    hoveredModule.value = null
  }
}

onMounted(async () => {
  loading.value = true
  try {
    const [mData, lData] = await Promise.all([
      getKnowledgeModules(),
      listCodingLessons()
    ])
    modules.value = (mData.items || []).sort((a, b) => (a.order || 0) - (b.order || 0))
    lessons.value = (lData.items || [])
      .filter(item => item.status === 'ready' && (item.lessonId || item.id))
      .sort((a, b) => (a.moduleOrder || 99) - (b.moduleOrder || 99) || a.title.localeCompare(b.title, 'zh-CN'))
  } catch (e) {
    console.error('Failed to load course picker:', e)
  } finally {
    loading.value = false
  }
  loadRecentLessons()
})

function onSelect(lesson) {
  const id = lesson.lessonId || lesson.id
  saveRecentLesson(lesson)
  emit('select', { ...lesson, realId: id })
}

function getCoverStyle(moduleOrder) {
  const palettes = [
    ['#2563eb', '#06b6d4'], ['#7c3aed', '#4f46e5'], ['#0891b2', '#0d9488'],
    ['#0284c7', '#6366f1'], ['#059669', '#65a30d'], ['#0f766e', '#0891b2'],
    ['#d97706', '#ea580c'], ['#dc2626', '#db2777'], ['#7c3aed', '#9333ea'],
    ['#e11d48', '#f97316'], ['#4f46e5', '#7c3aed'], ['#16a34a', '#0d9488'],
    ['#0284c7', '#2563eb'], ['#9333ea', '#db2777'], ['#334155', '#475569'],
  ]
  const [start, end] = palettes[(moduleOrder || 1) - 1] || palettes[0]
  return { background: `linear-gradient(135deg, ${start}, ${end})` }
}

function getIcon(moduleOrder) {
  if ([8, 9, 11].includes(moduleOrder)) return 'Files'
  if ([7, 10].includes(moduleOrder)) return 'TrendCharts'
  if (moduleOrder === 12) return 'Connection'
  if (moduleOrder === 13) return 'PieChart'
  if ([3, 4, 5, 6, 14].includes(moduleOrder)) return 'DataAnalysis'
  return moduleOrder === 15 ? 'Trophy' : 'Reading'
}

function getDifficultyType(d) {
  return { beginner: 'success', intermediate: 'warning', advanced: 'danger' }[d] || 'success'
}
function getDifficultyText(d) {
  return { beginner: '入门', intermediate: '进阶', advanced: '高阶' }[d] || '入门'
}
</script>

<style scoped>
.course-picker {
  padding: 20px 24px;
  background: #fafbfc;
  min-height: 100%;
}

.picker-header h2 {
  font-size: 22px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 4px;
}

.picker-subtitle {
  color: #606266;
  font-size: 13px;
  margin: 0 0 18px;
}

/* ===== 左右布局主体 ===== */
.picker-body {
  display: flex;
  gap: 20px;
  align-items: flex-start;
}

.selector-col {
  width: 360px;
  flex-shrink: 0;
}

.module-selector {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 16px;
  background: #fff;
  border-radius: 10px;
  border: 1px solid #e4e7ed;
}

.selector-label {
  font-size: 14px;
  color: #606266;
  font-weight: 500;
  white-space: nowrap;
}

.selector-tip {
  margin: 10px 0 0;
  font-size: 12px;
  color: #909399;
  padding: 0 4px;
}

.option-item {
  width: 100%;
  height: 100%;
}

.preview-col {
  flex: 1;
  min-width: 0;
  background: #fff;
  border-radius: 14px;
  border: 1px solid #e4e7ed;
  padding: 20px;
  min-height: 360px;
}

/* ===== 悬停预览 ===== */
.hover-preview {
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(4px); }
  to { opacity: 1; transform: translateY(0); }
}

.hover-header {
  display: flex;
  gap: 16px;
  margin-bottom: 18px;
  padding-bottom: 18px;
  border-bottom: 1px solid #ebeef5;
}

.hover-cover {
  width: 80px;
  height: 80px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  position: relative;
  flex-shrink: 0;
}

.hover-module-code {
  position: absolute;
  top: 8px;
  left: 8px;
  font-size: 11px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 999px;
  background: rgba(0, 0, 0, 0.18);
}

.hover-summary {
  flex: 1;
  min-width: 0;
}

.hover-title {
  margin: 0 0 8px;
  font-size: 18px;
  font-weight: 700;
  color: #1a1a2e;
}

.hover-desc {
  color: #606266;
  font-size: 13px;
  line-height: 1.6;
  margin: 0 0 10px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.hover-meta {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.hover-section-title {
  font-size: 14px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 12px;
}

.hover-lesson-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-height: 320px;
  overflow-y: auto;
  padding-right: 4px;
}

.hover-lesson {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 14px;
  border-radius: 8px;
  border: 1px solid #e4e7ed;
  cursor: pointer;
  transition: all 0.2s;
  gap: 10px;
}

.hover-lesson:hover {
  border-color: #409eff;
  background: #f5f7fa;
  transform: translateX(4px);
}

.hover-lesson-title {
  font-size: 14px;
  color: #303133;
  font-weight: 500;
  flex: 1;
  min-width: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.hover-lesson-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.hover-lesson-time {
  display: flex;
  align-items: center;
  gap: 3px;
  font-size: 12px;
  color: #909399;
}

.hover-enter {
  margin-top: 16px;
}

/* ===== 默认：推荐 + 最近 ===== */
.default-preview {
  animation: fadeIn 0.2s ease;
}

.empty-section {
  margin-bottom: 20px;
}

.empty-section-title {
  font-size: 15px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 12px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.section-icon {
  font-size: 18px;
}

.recommend-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.recommend-card {
  background: #fafbfc;
  border-radius: 10px;
  padding: 12px 14px;
  display: flex;
  gap: 12px;
  align-items: center;
  cursor: pointer;
  border: 1px solid #e4e7ed;
  transition: all 0.2s;
}

.recommend-card:hover {
  transform: translateX(4px);
  border-color: #409eff;
  box-shadow: 0 4px 12px rgba(64, 158, 255, 0.1);
}

.recommend-cover {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  flex-shrink: 0;
}

.recommend-info {
  flex: 1;
  min-width: 0;
}

.recommend-tag {
  display: inline-block;
  font-size: 11px;
  color: #409eff;
  background: #ecf5ff;
  padding: 1px 8px;
  border-radius: 4px;
  margin-bottom: 3px;
  font-weight: 500;
}

.recommend-title {
  font-size: 14px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 5px;
}

.recommend-meta {
  display: flex;
  align-items: center;
  gap: 8px;
}

.recommend-count {
  font-size: 12px;
  color: #909399;
}

.recent-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.recent-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  background: #fafbfc;
  border-radius: 8px;
  border: 1px solid #e4e7ed;
  cursor: pointer;
  transition: all 0.2s;
}

.recent-item:hover {
  border-color: #409eff;
  transform: translateX(4px);
}

.recent-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 8px;
  background: linear-gradient(135deg, #409eff, #67c23a);
  color: #fff;
  font-size: 11px;
  font-weight: 700;
  flex-shrink: 0;
}

.recent-info {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.recent-module {
  font-size: 11px;
  color: #909399;
}

.recent-item .recent-title {
  font-size: 13px;
  font-weight: 600;
  color: #303133;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.recent-time {
  font-size: 11px;
  color: #c0c4cc;
  white-space: nowrap;
  flex-shrink: 0;
}

/* 响应式：窄屏时上下堆叠 */
@media (max-width: 900px) {
  .picker-body {
    flex-direction: column;
  }
  .selector-col {
    width: 100%;
  }
}
</style>

