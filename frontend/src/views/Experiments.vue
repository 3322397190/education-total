<template>
  <div class="exp-page">
    <div class="head">
      <h2>代码实验（{{ items.length }}）</h2>
      <el-select v-model="moduleId" placeholder="按模块过滤" clearable style="width:240px" @change="load">
        <el-option v-for="m in modules" :key="m.id" :label="m.title_zh" :value="m.id" />
      </el-select>
    </div>
    <el-row :gutter="16">
      <el-col v-for="e in items" :key="e.id" :span="8" class="exp-col">
        <el-card class="exp-card" shadow="hover" @click="open(e)">
          <div class="exp-tags">
            <el-tag v-for="t in e.tags" :key="t" size="small" type="info" style="margin-right:4px">{{ t }}</el-tag>
          </div>
          <h3>{{ e.title_zh }}</h3>
          <div class="exp-en">{{ e.title_en }}</div>
          <p class="exp-bg">{{ e.background }}</p>
          <div class="exp-meta">
            <el-tag size="small">难度 {{ e.difficulty }}</el-tag>
            <el-tag size="small" type="success">{{ e.estimated_minutes }} 分钟</el-tag>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="dialogVisible" :title="current?.title_zh" width="80%">
      <div v-if="current">
        <h4>背景</h4>
        <p>{{ current.background }}</p>
        <h4>起始代码</h4>
        <pre class="code">{{ current.starter_code }}</pre>
        <h4>分步提示</h4>
        <ul>
          <li v-for="(h, i) in current.step_hints" :key="i">{{ h }}</li>
        </ul>
        <h4>学生代码</h4>
        <el-input v-model="userCode" type="textarea" :rows="10" />
        <div style="margin-top:8px">
          <el-button type="primary" @click="run">运行</el-button>
          <el-button @click="showAnswer = !showAnswer">{{ showAnswer ? '隐藏' : '显示' }} 参考答案</el-button>
        </div>
        <pre v-if="showAnswer" class="code">{{ current.reference_code }}</pre>
        <div v-if="result">
          <h4>运行结果</h4>
          <el-alert v-if="result.error_message" type="error" :title="result.error_message" :closable="false" />
          <pre class="code" v-if="result.stdout">{{ result.stdout }}</pre>
          <pre class="code" v-if="result.stderr">{{ result.stderr }}</pre>
          <el-tag :type="result.passed ? 'success' : 'danger'">
            {{ result.passed ? '已通过' : '未通过' }} · {{ result.execution_time }}s
          </el-tag>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listExperiments, getExperiment, submitExperiment, listModules } from '../api/curriculum'

const items = ref([])
const modules = ref([])
const moduleId = ref('')
const dialogVisible = ref(false)
const current = ref(null)
const userCode = ref('')
const showAnswer = ref(false)
const result = ref(null)

onMounted(async () => {
  const r = await listModules()
  modules.value = r.data.items
  await load()
})

async function load() {
  const r = await listExperiments({ module_id: moduleId.value, limit: 100 })
  items.value = r.data.items
}

async function open(e) {
  const r = await getExperiment(e.id)
  current.value = r.data
  userCode.value = e.starter_code || ''
  result.value = null
  showAnswer.value = false
  dialogVisible.value = true
}

async function run() {
  const r = await submitExperiment(current.value.id, { user_id: 1, code: userCode.value })
  result.value = r.data
}
</script>

<style scoped>
.exp-page { padding: 16px 20px; }
.head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.exp-col { margin-bottom: 16px; }
.exp-card { cursor: pointer; height: 220px; }
.exp-tags { margin-bottom: 4px; }
.exp-card h3 { font-size: 16px; margin: 8px 0 4px; }
.exp-en { font-size: 12px; color: #909399; }
.exp-bg { font-size: 13px; color: #606266; margin: 8px 0; height: 50px; overflow: hidden; }
.exp-meta { display: flex; gap: 6px; }
.code {
  background: #2b2b2b;
  color: #a9b7c6;
  padding: 12px;
  border-radius: 6px;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 13px;
  white-space: pre-wrap;
}
</style>
