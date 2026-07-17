<template>
  <div class="rag-page">
    <div class="head">
      <h2>RAG 智能问答（基于课程知识库）</h2>
      <div>
        <el-button @click="rebuild" :loading="rebuilding">重建索引</el-button>
        <el-tag>已索引：{{ indexStats.documents || 0 }} 文档 / {{ indexStats.chunks || 0 }} 块</el-tag>
      </div>
    </div>
    <el-input v-model="q" placeholder="问：什么是信息熵？" type="textarea" :rows="3" />
    <el-button type="primary" style="margin-top:8px" @click="ask">提问</el-button>

    <div v-if="answer" class="answer">
      <h3>回答</h3>
      <div style="white-space: pre-wrap">{{ answer }}</div>
      <p v-if="usedLlm" style="color:#67c23a">（已用 LLM 润色）</p>
      <h3>引用证据（{{ evidence.length }}）</h3>
      <el-card v-for="(e, i) in evidence" :key="i" class="ev-card">
        <div class="ev-head">
          <el-tag size="small">{{ e.doc_type }}</el-tag>
          <el-tag size="small" type="info" style="margin-left:4px">{{ e.module_id || '通用' }}</el-tag>
          <el-tag size="small" type="warning" style="margin-left:4px">score {{ e.score }}</el-tag>
          <span class="ev-title">{{ e.title }}</span>
        </div>
        <pre class="ev-content">{{ e.content }}</pre>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { askRag, rebuildRag, getStats } from '../api/curriculum'

const q = ref('什么是信息熵？')
const answer = ref('')
const evidence = ref([])
const usedLlm = ref(false)
const rebuilding = ref(false)
const indexStats = ref({})

onMounted(async () => {
  const r = await getStats()
  indexStats.value = r.data
})

async function ask() {
  const r = await askRag({ question: q.value, top_k: 5, use_llm: false })
  answer.value = r.data.answer
  evidence.value = r.data.evidence
  usedLlm.value = r.data.used_llm
}

async function rebuild() {
  rebuilding.value = true
  try {
    await rebuildRag()
    const r = await getStats()
    indexStats.value = r.data
  } finally {
    rebuilding.value = false
  }
}
</script>

<style scoped>
.rag-page { padding: 16px 20px; }
.head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
.answer { margin-top: 16px; }
.ev-card { margin-bottom: 8px; }
.ev-head { display: flex; align-items: center; gap: 4px; margin-bottom: 6px; }
.ev-title { margin-left: 8px; font-weight: 600; }
.ev-content {
  background: #f5f7fa;
  padding: 8px;
  border-radius: 4px;
  font-size: 12px;
  white-space: pre-wrap;
  margin: 0;
}
</style>
