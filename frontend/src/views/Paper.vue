<template>
  <div class="paper-page">
    <h2>综合试卷</h2>
    <el-row :gutter="16">
      <el-col v-for="p in items" :key="p.id" :span="12" class="paper-col">
        <el-card class="paper-card" shadow="hover" @click="open(p)">
          <h3>{{ p.title_zh }}</h3>
          <div>{{ p.title_en }}</div>
          <p>{{ p.description }}</p>
          <div>
            <el-tag size="small" type="info">{{ p.total_questions }} 题</el-tag>
            <el-tag size="small" type="success">{{ p.total_score }} 分</el-tag>
            <el-tag size="small" type="warning">{{ p.time_limit_minutes }} 分钟</el-tag>
            <el-tag size="small">难度 {{ p.difficulty }}</el-tag>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="dialogVisible" :title="current?.title_zh" width="90%">
      <div v-if="current">
        <p>{{ current.description }}</p>
        <el-tag v-for="m in current.module_ids" :key="m" size="small" style="margin-right:4px">{{ m }}</el-tag>
        <el-divider />
        <div v-for="(q, i) in current.questions" :key="q.id" class="q-item">
          <h4>{{ i+1 }}. {{ q.stem }}</h4>
          <p v-for="(o, idx) in q.options" :key="idx" class="opt">{{ o }}</p>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listPapers, getPaper } from '../api/curriculum'

const items = ref([])
const dialogVisible = ref(false)
const current = ref(null)

onMounted(async () => {
  const r = await listPapers()
  items.value = r.data.items
})

async function open(p) {
  const r = await getPaper(p.id)
  current.value = r.data
  dialogVisible.value = true
}
</script>

<style scoped>
.paper-page { padding: 16px 20px; }
.paper-col { margin-bottom: 16px; }
.paper-card { cursor: pointer; }
.q-item { margin-bottom: 16px; }
.opt { margin: 4px 0; }
</style>
