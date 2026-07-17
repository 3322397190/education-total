<template>
  <div class="glossary-page">
    <div class="head">
      <h2>中英文术语表 ({{ filtered.length }} / {{ items.length }})</h2>
      <el-input v-model="q" placeholder="搜中文 / 英文 / 定义" style="max-width: 400px" clearable />
    </div>
    <el-input v-model="moduleId" placeholder="按模块 ID 过滤（如 m01-introduction）" style="max-width: 400px; margin-top: 8px" clearable />
    <el-table :data="filtered" stripe height="calc(100vh - 200px)" style="margin-top: 12px">
      <el-table-column prop="term_zh" label="中文" width="180" />
      <el-table-column prop="term_en" label="English" width="220" />
      <el-table-column prop="module_id" label="模块" width="200" />
      <el-table-column prop="definition_zh" label="中文定义" />
    </el-table>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { listGlossary } from '../api/curriculum'

const items = ref([])
const q = ref('')
const moduleId = ref('')

onMounted(async () => {
  const r = await listGlossary({ limit: 500 })
  items.value = r.data.items
})

const filtered = computed(() => {
  return items.value.filter(it => {
    if (moduleId.value && it.module_id !== moduleId.value) return false
    if (!q.value) return true
    const ql = q.value.toLowerCase()
    return (it.term_zh && it.term_zh.includes(q.value)) ||
           (it.term_en && it.term_en.toLowerCase().includes(ql)) ||
           (it.definition_zh && it.definition_zh.includes(q.value))
  })
})
</script>

<style scoped>
.glossary-page {
  padding: 16px 20px;
}
.head {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
