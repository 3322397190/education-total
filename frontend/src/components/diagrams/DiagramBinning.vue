<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 280" class="diag-svg">
      <!-- 原始值散点 -->
      <text x="20" y="20" font-size="12" font-weight="600" fill="#303133">原始连续值</text>
      <g v-for="(v, i) in points" :key="'p'+i">
        <circle :cx="20 + i*8" :cy="60 + Math.random()*100" r="3" fill="#409EFF" opacity="0.6"/>
      </g>
      <!-- 分箱区间 -->
      <text x="20" y="200" font-size="12" font-weight="600" fill="#303133">分箱后 (等宽 5 段)</text>
      <g v-for="(b, i) in bins" :key="'b'+i">
        <rect :x="20+i*100" y="210" :width="100" :height="40" :fill="b.color" stroke="#fff"/>
        <text :x="20+i*100+50" y="234" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">{{ b.label }}</text>
        <text :x="20+i*100+50" y="248" text-anchor="middle" font-size="10" fill="#fff">n={{ b.count }}</text>
      </g>
    </svg>
    <div class="legend">
      <strong>三种分箱法：</strong>
      <el-tag>等宽</el-tag> 区间宽度相同，对异常值敏感
      <el-tag type="success">等频</el-tag> 每箱样本数相同
      <el-tag type="warning">基于决策树</el-tag> 监督学习，最优划分
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const points = ref(Array.from({length: 50}))
const bins = [
  { label: '[0,20)', count: 6, color: '#5470c6' },
  { label: '[20,40)', count: 12, color: '#91cc75' },
  { label: '[40,60)', count: 16, color: '#fac858' },
  { label: '[60,80)', count: 12, color: '#ee6666' },
  { label: '[80,100)', count: 4, color: '#73c0de' },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.legend{margin-top:8px;font-size:12px;color:#606266;display:flex;gap:6px;flex-wrap:wrap;align-items:center}.legend strong{margin-right:6px}</style>
