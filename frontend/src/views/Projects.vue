<template>
  <div class="proj-page">
    <h2>综合项目（{{ items.length }}）</h2>
    <el-row :gutter="16">
      <el-col v-for="p in items" :key="p.id" :span="8" class="proj-col">
        <el-card class="proj-card" shadow="hover" @click="open(p)">
          <h3>{{ p.title_zh }}</h3>
          <div class="proj-en">{{ p.title_en }}</div>
          <p>{{ p.description }}</p>
          <div>
            <el-tag v-for="t in p.tags" :key="t" size="small" style="margin-right:4px">{{ t }}</el-tag>
            <el-tag size="small" type="warning">难度 {{ p.difficulty }}</el-tag>
            <el-tag size="small" type="info">{{ p.estimated_hours }}h</el-tag>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="dialogVisible" :title="current?.title_zh" width="80%">
      <div v-if="current">
        <h4>项目描述</h4>
        <p>{{ current.description }}</p>
        <h4>涉及模块</h4>
        <el-tag v-for="m in current.module_ids" :key="m" size="small" style="margin-right:4px">{{ m }}</el-tag>
        <h4>项目步骤</h4>
        <el-steps :active="current.steps.length" finish-status="success" direction="vertical">
          <el-step v-for="s in current.steps" :key="s.id" :title="s.title" :description="s.task + '（评估：' + s.evaluation + '）'" />
        </el-steps>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listProjects, getProject } from '../api/curriculum'

const items = ref([])
const dialogVisible = ref(false)
const current = ref(null)

onMounted(async () => {
  const r = await listProjects()
  items.value = r.data.items
})

async function open(p) {
  const r = await getProject(p.id)
  current.value = r.data
  dialogVisible.value = true
}
</script>

<style scoped>
.proj-page { padding: 16px 20px; }
.proj-col { margin-bottom: 16px; }
.proj-card { cursor: pointer; height: 220px; }
.proj-en { font-size: 12px; color: #909399; margin-bottom: 4px; }
</style>
