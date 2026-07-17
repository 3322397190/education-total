<template>
  <div class="diag-box">
    <el-radio-group v-model="mode" size="small">
      <el-radio-button value="raw">原始</el-radio-button>
      <el-radio-button value="minmax">Min-Max 归一化</el-radio-button>
      <el-radio-button value="zscore">Z-Score 标准化</el-radio-button>
    </el-radio-group>
    <svg viewBox="0 0 560 240" class="diag-svg">
      <!-- 坐标轴 -->
      <line x1="40" y1="200" x2="540" y2="200" stroke="#909399"/>
      <line x1="40" y1="20" x2="40" y2="200" stroke="#909399"/>
      <!-- 散点 -->
      <g v-for="(p, i) in points" :key="i">
        <circle :cx="p.x" :cy="p.y" r="4" fill="#409EFF" opacity="0.7">
          <title>值={{ p.label }}</title>
        </circle>
      </g>
      <text x="540" y="218" text-anchor="end" font-size="11" fill="#606266">数据点</text>
      <text x="20" y="20" font-size="11" fill="#606266">分布</text>
    </svg>
    <div class="formula">
      <template v-if="mode==='minmax'">
        \( x' = \dfrac{x - \min(x)}{\max(x) - \min(x)} \)
        <div class="hint">结果区间 [0,1]，对极值敏感（异常点会压缩其它点）</div>
      </template>
      <template v-else-if="mode==='zscore'">
        \( x' = \dfrac{x - \mu}{\sigma} \)
        <div class="hint">结果均值 0 方差 1，线性模型/PCA/SVM 必需</div>
      </template>
      <template v-else>
        <div class="hint">原始量纲直接使用，距离类算法会被大值主导</div>
      </template>
    </div>
  </div>
</template>
<script setup>
import { ref, computed } from 'vue'
const mode = ref('raw')
const raw = [10, 12, 15, 14, 13, 16, 100, 11, 14, 15, 13, 12, 18, 20, 19]
const points = computed(() => {
  if (mode.value === 'raw') return raw.map((v, i) => ({ x: 60 + i*30, y: 200 - v*1.5, label: v }))
  if (mode.value === 'minmax') {
    const min = Math.min(...raw), max = Math.max(...raw)
    return raw.map((v, i) => ({ x: 60 + i*30, y: 200 - (v-min)/(max-min)*180, label: v.toFixed(1) }))
  }
  // zscore
  const mu = raw.reduce((a,b)=>a+b,0)/raw.length
  const sigma = Math.sqrt(raw.reduce((a,b)=>a+(b-mu)**2,0)/raw.length)
  return raw.map((v, i) => ({ x: 60 + i*30, y: 200 - ((v-mu)/sigma)*40 + 100, label: ((v-mu)/sigma).toFixed(2) }))
})
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px;margin:8px 0}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133}.formula .hint{font-size:12px;color:#606266;margin-top:4px}</style>
