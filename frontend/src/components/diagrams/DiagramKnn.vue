<template>
  <div class="diag-box">
    <el-row :gutter="12">
      <el-col :span="12">
        <div class="tip">训练样本（K=5，蓝色=正、红色=负）。改变 K 值查看分类结果。</div>
        <el-slider v-model="k" :min="1" :max="15" :step="2" show-stops/>
        <div class="knn-vote">投票结果：<b :style="{color: resultColor}">{{ result }}</b></div>
      </el-col>
      <el-col :span="12">
        <svg viewBox="0 0 360 280" class="diag-svg">
          <g v-for="(p, i) in train" :key="'t'+i" :class="['pt', inCircle(p) ? 'in' : 'out']">
            <circle :cx="p.x" :cy="p.y" r="6" :fill="p.y > 0 ? '#5470c6' : '#F56C6C'"/>
          </g>
          <!-- 查询点 -->
          <circle cx="180" cy="140" r="8" fill="#E6A23C" stroke="#fff" stroke-width="2"/>
          <!-- 邻域圆 -->
          <circle cx="180" cy="140" :r="radius" fill="none" stroke="#67C23A" stroke-width="2" stroke-dasharray="3 3"/>
          <text x="180" y="140" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">?</text>
        </svg>
      </el-col>
    </el-row>
  </div>
</template>
<script setup>
import { ref, computed } from 'vue'
const k = ref(5)
const radius = ref(75)
// 简化版：随机点 + 查询点距离
const train = ref(Array.from({length: 30}, (_, i) => ({
  x: 40 + (i*11 % 320), y: 20 + (i*17 % 240),
  cls: (i*7) % 3 === 0 ? -1 : 1
})))
function inCircle(p) {
  const dx = p.x - 180, dy = p.y - 140
  return dx*dx + dy*dy < radius.value * radius.value
}
const result = computed(() => {
  // 简化逻辑：邻域内蓝色多→正
  const inPts = train.value.filter(p => inCircle(p))
  const pos = inPts.filter(p => p.cls === 1).length
  const neg = inPts.length - pos
  if (pos > neg) return '正类 (+)'
  if (neg > pos) return '负类 (−)'
  return '平票 → 拒识/距离加权'
})
const resultColor = computed(() => result.value.startsWith('正') ? '#5470c6' : '#F56C6C')
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.knn-vote{font-size:14px;color:#303133;margin-top:8px}.pt.in{opacity:1}.pt.out{opacity:0.3}.tip{font-size:12px;color:#606266;margin-bottom:8px}</style>
