<template>
  <div class="quiz-page">
    <el-container>
      <el-aside :width="asideWidth" class="aside">
        <h3>题库</h3>
        <el-input v-model="search" placeholder="搜题目关键词" clearable size="small" />
        <el-select v-model="moduleId" placeholder="模块" clearable size="small" style="margin-top:8px;width:100%">
          <el-option v-for="m in modules" :key="m.id" :label="m.title_zh" :value="m.id" />
        </el-select>
        <el-select v-model="type" placeholder="题型" clearable size="small" style="margin-top:8px;width:100%">
          <el-option label="单选" value="single_choice" />
          <el-option label="多选" value="multiple_choice" />
          <el-option label="判断" value="true_false" />
          <el-option label="填空" value="fill_blank" />
          <el-option label="计算" value="calculation" />
          <el-option label="编程" value="coding" />
        </el-select>
        <el-button type="primary" size="small" style="width:100%;margin-top:8px" @click="load">筛选</el-button>

        <el-divider />

        <h3>参数化生成器（20 个）</h3>
        <div class="gen-list">
          <el-tag v-for="g in generators" :key="g" class="gen-tag" @click="runGen(g)">
            {{ genName(g) }}
          </el-tag>
        </div>
      </el-aside>
      <el-main>
        <div class="header">
          <h2>题目练习（学生视图：答案已隐藏）</h2>
          <div>
            <el-tag>显示 {{ questions.length }} 题</el-tag>
            <el-button type="warning" size="small" style="margin-left:8px" @click="submitAll">提交判题</el-button>
            <el-button size="small" @click="load">刷新</el-button>
          </div>
        </div>

        <div v-if="generated" class="gen-card">
          <h3>参数化生成题目：{{ genName(generatedType) }}</h3>
          <p>{{ generated.stem }}</p>
          <p v-if="generated.options && generated.options.length">
            <span v-for="(o, i) in generated.options" :key="i" class="opt">{{ o }}</span>
          </p>
          <el-alert type="info" :closable="false" v-if="generated.explanation">
            解析：{{ generated.explanation }}
          </el-alert>
        </div>

        <el-card v-for="(q, i) in questions" :key="q.id" class="q-card">
          <div class="q-head">
            <el-tag size="small">{{ q.type }}</el-tag>
            <el-tag size="small" type="info" style="margin-left:4px">{{ q.module_id }}</el-tag>
            <el-tag size="small" type="warning" style="margin-left:4px">难度 {{ q.difficulty }}</el-tag>
            <el-tag size="small" type="success" style="margin-left:4px">{{ q.bloom_level }}</el-tag>
            <span class="q-id">{{ q.id }}</span>
          </div>
          <h4>{{ i+1 }}. {{ q.stem }}</h4>
          <el-radio-group v-if="q.type === 'single_choice' || q.type === 'true_false'" v-model="answers[q.id]">
            <el-radio v-for="(o, idx) in q.options" :key="idx" :value="String.fromCharCode(65+idx)">{{ o }}</el-radio>
          </el-radio-group>
          <el-radio-group v-else-if="q.type === 'multiple_choice'" v-model="answers[q.id]">
            <el-checkbox-group v-model="answers[q.id]">
              <el-checkbox v-for="(o, idx) in q.options" :key="idx" :value="String.fromCharCode(65+idx)">{{ o }}</el-checkbox>
            </el-checkbox-group>
          </el-radio-group>
          <el-input v-else-if="q.type === 'fill_blank' || q.type === 'short_answer'" v-model="answers[q.id]" type="text" />
          <el-input v-else-if="q.type === 'coding'" v-model="answers[q.id]" type="textarea" :rows="6" />
          <el-input v-else v-model="answers[q.id]" type="textarea" :rows="3" />
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listQuestions, checkAnswers, listGenerators, runGenerator, listModules } from '../api/curriculum'

const questions = ref([])
const answers = ref({})
const search = ref('')
const moduleId = ref('')
const type = ref('')
const modules = ref([])
const generators = ref([])
const generated = ref(null)
const generatedType = ref('')

onMounted(async () => {
  const r = await listModules()
  modules.value = r.data.items
  const g = await listGenerators()
  generators.value = g.data
  await load()
})

async function load() {
  const r = await listQuestions({ limit: 20, module_id: moduleId.value, type: type.value })
  questions.value = r.data.items
  // 重置答案
  for (const q of questions.value) answers.value[q.id] = q.type === 'multiple_choice' ? [] : ''
}

async function submitAll() {
  const payload = { user_id: 1, answers: answers.value }
  const r = await checkAnswers(payload)
  const { correct, total, accuracy, results } = r.data
  alert(`提交 ${total} 题，对 ${correct} 题，正确率 ${(accuracy*100).toFixed(1)}%\n\n点击"确定"查看详细结果`)
  // 在控制台打印
  console.log('Results:', results)
}

async function runGen(name) {
  const r = await runGenerator(name, { seed: Math.floor(Math.random() * 100) })
  generated.value = r.data
  generatedType.value = name
}

function genName(name) {
  return {
    mean: '均值', std: '标准差', euclidean: '欧氏距离', manhattan: '曼哈顿距离',
    minmax: 'Min-Max', zscore: 'Z-score', confusion: '混淆矩阵', precision: '精确率',
    f1: 'F1', entropy: '信息熵', gini: 'Gini', ig: '信息增益',
    mse: 'MSE', r2: 'R²', support: '支持度', confidence: '置信度', lift: '提升度',
    'kmeans-sse': 'K-means SSE', silhouette: '轮廓系数', dbscan: 'DBSCAN 点类型'
  }[name] || name
}
</script>

<style scoped>
.quiz-page { height: 100%; }
.el-container { height: calc(100vh - 60px); }
.aside {
  background: #fafbfc;
  border-right: 1px solid #ebeef5;
  padding: 16px;
  overflow-y: auto;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.q-card {
  margin-bottom: 12px;
}
.q-head {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-bottom: 8px;
}
.q-id {
  margin-left: auto;
  font-size: 12px;
  color: #909399;
}
.gen-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 8px;
}
.gen-tag {
  cursor: pointer;
}
.gen-card {
  background: #fdf6ec;
  border: 1px solid #faecd8;
  padding: 12px;
  border-radius: 8px;
  margin-bottom: 16px;
}
.opt {
  display: block;
  margin: 4px 0;
}
</style>
