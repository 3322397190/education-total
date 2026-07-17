<template>
  <div class="curriculum-page">
    <el-container>
      <el-aside :width="asideWidth" class="aside">
        <div class="aside-header">
          <el-button v-if="lesson" :icon="ArrowLeft" @click="goBack" size="small">返回</el-button>
          <span class="aside-title">数据挖掘 · {{ lesson ? '课程' : '模块' }}</span>
        </div>
        <div v-if="!lesson">
          <div
            v-for="m in modules"
            :key="m.id"
            :class="['module-item', { active: selectedModule && selectedModule.id === m.id }]"
            @click="selectModule(m)"
          >
            <div class="module-order">M{{ m.order }}</div>
            <div class="module-info">
              <div class="module-title">{{ m.title_zh }}</div>
              <div class="module-meta">{{ m.lesson_count }} 课 · {{ m.estimated_hours }}h · {{ difficultyLabel(m.difficulty) }}</div>
            </div>
          </div>
        </div>
        <div v-else class="lesson-list">
          <div class="module-banner">
            <div class="module-banner-title">{{ selectedModule.title_zh }}</div>
          </div>
          <div
            v-for="l in selectedModuleLessons"
            :key="l.id"
            :class="['lesson-item', { active: l.id === lesson.id }]"
            @click="openLesson(l)"
          >
            <div class="lesson-order">L{{ l.order }}</div>
            <div class="lesson-title">{{ l.title_zh }}</div>
          </div>
        </div>
      </el-aside>
      <el-main>
        <div v-if="!selectedModule && !lesson" class="placeholder">
          <h1>选择模块开始学习</h1>
          <p>本平台覆盖 15 个数据挖掘模块，共 199 节课。点击左侧任一模块开始浏览。</p>
          <el-row :gutter="16" class="stat-row">
            <el-col :span="4" v-for="(v, k) in stats" :key="k">
              <el-card class="stat-card">
                <div class="stat-label">{{ statLabel(k) }}</div>
                <div class="stat-value">{{ v }}</div>
              </el-card>
            </el-col>
          </el-row>
        </div>

        <!-- 模块详情 -->
        <div v-else-if="selectedModule && !lesson" class="module-view">
          <h1>{{ selectedModule.title_zh }} <small>{{ selectedModule.title_en }}</small></h1>
          <el-tag>{{ difficultyLabel(selectedModule.difficulty) }}</el-tag>
          <el-tag type="info" style="margin-left:8px">{{ selectedModule.lesson_count }} 节课 · {{ selectedModule.estimated_hours }}h</el-tag>
          <p class="module-desc">{{ selectedModule.description || '本模块系统介绍 ' + selectedModule.title_zh + ' 的核心概念、原理与实践。' }}</p>

          <h2>课程目录</h2>
          <el-row :gutter="16">
            <el-col :span="8" v-for="l in selectedModuleLessons" :key="l.id" class="lesson-card-col">
              <el-card class="lesson-card" shadow="hover" @click="openLesson(l)">
                <div class="lesson-card-head">
                  <el-tag size="small">L{{ l.order }}</el-tag>
                  <el-tag :type="l.status === 'published' ? 'success' : 'info'" size="small" style="margin-left:6px">
                    {{ l.status === 'published' ? '已发布' : '草稿' }}
                  </el-tag>
                </div>
                <div class="lesson-card-title">{{ l.title_zh }}</div>
                <div class="lesson-card-meta">{{ l.estimated_minutes || 30 }} 分钟</div>
                <el-button type="primary" size="small" plain>开始学习 →</el-button>
              </el-card>
            </el-col>
          </el-row>
        </div>

        <!-- 课程详情 -->
        <div v-else-if="lesson" class="lesson-view">
          <div class="lesson-breadcrumb">
            <span @click="goBackToModule">{{ selectedModule.title_zh }}</span>
            <el-icon><ArrowRight /></el-icon>
            <span>{{ lesson.title_zh }}</span>
          </div>
          <h1>{{ lesson.title_zh }} <small>{{ lesson.title_en }}</small></h1>
          <div class="lesson-meta">
            <el-tag>L{{ lesson.order }}</el-tag>
            <el-tag type="info">{{ lesson.estimated_minutes }} 分钟</el-tag>
            <el-tag type="success">已发布</el-tag>
            <span v-if="lesson.prev_lesson" class="nav-link" @click="openLessonById(lesson.prev_lesson.id)">← 上一节</span>
            <span v-if="lesson.next_lesson" class="nav-link" @click="openLessonById(lesson.next_lesson.id)">下一节 →</span>
          </div>

          <el-card class="lesson-card-block" v-if="lesson.real_world_intro">
            <template #header>🌍 现实问题导入</template>
            <div v-html="formatContent(lesson.real_world_intro)"></div>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.diagram && diagramComponent(lesson.diagram)">
            <template #header>🧩 原创图示 / 互动 · {{ lesson.diagram }}</template>
            <component :is="diagramComponent(lesson.diagram)"/>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.explanation_simple">
            <template #header>💡 通俗解释</template>
            <div v-html="formatContent(lesson.explanation_simple)"></div>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.definition_strict">
            <template #header>📐 严格定义</template>
            <div v-html="formatContent(lesson.definition_strict)"></div>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.learning_objectives && lesson.learning_objectives.length">
            <template #header>🎯 学习目标</template>
            <ul>
              <li v-for="(obj, i) in lesson.learning_objectives" :key="i">{{ obj }}</li>
            </ul>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.sections && lesson.sections.length">
            <template #header>📚 课程正文</template>
            <div v-for="(s, i) in lesson.sections" :key="i" class="section-block">
              <h3>{{ s.heading }}</h3>
              <pre v-if="s.type === 'code'" class="code-block">{{ s.content }}</pre>
              <div v-else class="sec-text" v-html="formatContent(s.content)"></div>
            </div>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.common_mistakes && lesson.common_mistakes.length">
            <template #header>⚠️ 常见错误（至少 3 条）</template>
            <ul class="mistake-list">
              <li v-for="(m, i) in lesson.common_mistakes" :key="i">{{ m }}</li>
            </ul>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.lesson_summary && lesson.lesson_summary.length">
            <template #header>✅ 本节总结（至少 5 条）</template>
            <ul class="summary-list">
              <li v-for="(s, i) in lesson.lesson_summary" :key="i">{{ s }}</li>
            </ul>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.glossary && lesson.glossary.length">
            <template #header>📖 本节术语</template>
            <el-table :data="lesson.glossary" size="small" border>
              <el-table-column prop="zh" label="中文" width="180" />
              <el-table-column prop="en" label="English" />
            </el-table>
          </el-card>

          <el-card class="lesson-card-block" v-if="lesson.source_refs && lesson.source_refs.length">
            <template #header>📚 来源引用</template>
            <ul>
              <li v-for="(s, i) in lesson.source_refs" :key="i">
                <el-tag size="small">{{ s.slug }}</el-tag>
                <span style="margin-left:8px">{{ s.file }}</span>
                <span v-if="s.slideNumber" style="margin-left:8px;color:#909399">第 {{ s.slideNumber }} 页</span>
              </li>
            </ul>
          </el-card>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowLeft, ArrowRight } from '@element-plus/icons-vue'
import {
  listModules, getModule, getLesson, getStats
} from '../api/curriculum'
import { DIAGRAMS } from '../components/diagrams'

const route = useRoute()
const router = useRouter()

const modules = ref([])
const selectedModule = ref(null)
const selectedModuleLessons = ref([])
const lesson = ref(null)
const stats = ref({})
const asideWidth = ref('320px')

onMounted(async () => {
  // 模块列表
  const r = await listModules()
  modules.value = r.data.items
  // 统计
  const rs = await getStats()
  stats.value = rs.data
  // 如果有 query moduleId，自动选中
  if (route.query.module) {
    await selectModuleById(route.query.module)
  }
})

async function selectModule(m) {
  const r = await getModule(m.id)
  selectedModule.value = r.data
  selectedModuleLessons.value = r.data.lessons
  lesson.value = null
  asideWidth.value = '320px'
}

async function selectModuleById(id) {
  const m = modules.value.find(x => x.id === id)
  if (m) await selectModule(m)
}

async function openLesson(l) {
  const r = await getLesson(l.id)
  lesson.value = r.data
  asideWidth.value = '380px'
}

async function openLessonById(id) {
  const r = await getLesson(id)
  lesson.value = r.data
  if (r.data.module) {
    const m = modules.value.find(x => x.id === r.data.module.id)
    if (m && (!selectedModule.value || selectedModule.value.id !== m.id)) {
      await selectModule(m)
    }
  }
}

function goBack() {
  lesson.value = null
}

function goBackToModule() {
  lesson.value = null
}

function difficultyLabel(d) {
  return { beginner: '入门', intermediate: '进阶', advanced: '高级' }[d] || d
}

function statLabel(k) {
  return {
    modules: '模块', lessons: '课程', lessons_published: '已发布课',
    glossary: '术语', questions: '题目', questions_published: '已发布题',
    experiments: '实验', papers: '试卷', projects: '项目',
    rag_documents: 'RAG 文档', rag_chunks: 'RAG 块', golden_qa: '黄金问答'
  }[k] || k
}

function diagramComponent(name) {
  return DIAGRAMS[name] || null
}

function formatContent(text) {
  if (!text) return ''
  let html = text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
  html = html.replace(/\[img:([^\]]+)\]/g, (_, path) => {
    return `<img src="/static/materials/${path}" alt="${path}" class="content-img" loading="lazy" />`
  })
  html = html.replace(/\n/g, '<br>')
  return html
}
</script>

<style scoped>
.curriculum-page {
  height: 100%;
}
.el-container {
  height: calc(100vh - 60px);
}
.aside {
  background: #fafbfc;
  border-right: 1px solid #ebeef5;
  overflow-y: auto;
  padding: 12px;
}
.aside-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
  padding: 6px 4px;
}
.aside-title {
  font-weight: 600;
  font-size: 14px;
  color: #303133;
}
.module-item {
  display: flex;
  gap: 10px;
  padding: 10px;
  border-radius: 8px;
  cursor: pointer;
  margin-bottom: 4px;
  transition: background .15s;
}
.module-item:hover {
  background: #ecf5ff;
}
.module-item.active {
  background: #409eff;
  color: #fff;
}
.module-item.active .module-meta {
  color: rgba(255,255,255,.85);
}
.module-order {
  font-weight: 700;
  font-size: 12px;
  color: #409eff;
  min-width: 32px;
}
.module-item.active .module-order {
  color: #fff;
}
.module-title {
  font-size: 13px;
  font-weight: 600;
  line-height: 1.4;
}
.module-meta {
  font-size: 11px;
  color: #909399;
  margin-top: 2px;
}
.lesson-item {
  display: flex;
  gap: 8px;
  padding: 8px 10px;
  border-radius: 6px;
  cursor: pointer;
  margin-bottom: 2px;
  font-size: 13px;
}
.lesson-item:hover {
  background: #ecf5ff;
}
.lesson-item.active {
  background: #409eff;
  color: #fff;
}
.lesson-order {
  font-weight: 600;
  color: #909399;
  min-width: 28px;
}
.lesson-item.active .lesson-order {
  color: #fff;
}
.module-banner {
  padding: 8px 10px;
  background: linear-gradient(135deg, #409eff, #67c23a);
  color: #fff;
  border-radius: 6px;
  margin-bottom: 8px;
}
.module-banner-title {
  font-weight: 600;
  font-size: 14px;
}
.placeholder {
  text-align: center;
  padding: 40px 20px;
}
.placeholder h1 {
  font-size: 24px;
  margin-bottom: 12px;
}
.stat-row {
  margin-top: 32px;
}
.stat-card {
  text-align: center;
}
.stat-label {
  font-size: 12px;
  color: #909399;
}
.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #409eff;
  margin-top: 4px;
}
.module-view h1, .lesson-view h1 {
  margin: 0 0 12px;
  font-size: 22px;
}
.module-view h1 small, .lesson-view h1 small {
  color: #909399;
  font-size: 14px;
  font-weight: 400;
  margin-left: 8px;
}
.module-desc {
  color: #606266;
  margin: 16px 0;
}
.lesson-card-col {
  margin-bottom: 16px;
}
.lesson-card {
  cursor: pointer;
  height: 160px;
  display: flex;
  flex-direction: column;
}
.lesson-card-head {
  margin-bottom: 8px;
}
.lesson-card-title {
  font-size: 14px;
  font-weight: 600;
  margin: 6px 0;
  line-height: 1.4;
  flex: 1;
}
.lesson-card-meta {
  font-size: 12px;
  color: #909399;
  margin-bottom: 8px;
}
.lesson-breadcrumb {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: #909399;
  margin-bottom: 8px;
}
.lesson-breadcrumb span:first-child {
  cursor: pointer;
  color: #409eff;
}
.lesson-meta {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}
.nav-link {
  cursor: pointer;
  color: #409eff;
  font-size: 13px;
  margin-left: auto;
}
.nav-link:last-child {
  margin-left: 0;
}
.lesson-card-block {
  margin-bottom: 16px;
}
.section-block {
  margin-bottom: 16px;
}
.section-block h3 {
  font-size: 16px;
  margin: 0 0 8px;
  color: #303133;
}
.code-block {
  background: #2b2b2b;
  color: #a9b7c6;
  padding: 12px;
  border-radius: 6px;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 13px;
  overflow-x: auto;
}
.mistake-list, .summary-list {
  margin: 0;
  padding-left: 20px;
  line-height: 1.8;
}
.sec-text { color: #303133; line-height: 1.7; font-size: 14px; margin: 4px 0; }
.content-img { max-width: 100%; height: auto; display: block; margin: 16px auto; border-radius: 10px; box-shadow: 0 4px 16px rgba(0,0,0,.08); background: #fff; }
</style>
