<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 280" class="diag-svg">
      <!-- Y 轴 -->
      <line x1="60" y1="20" x2="60" y2="220" stroke="#606266" stroke-width="1"/>
      <line x1="60" y1="220" x2="540" y2="220" stroke="#606266" stroke-width="1"/>
      <!-- 中位线 -->
      <line x1="60" :y1="medianY" x2="540" :y2="medianY" stroke="#67C23A" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="544" :y="medianY+4" font-size="11" fill="#67C23A">中位数</text>
      <!-- 盒 -->
      <rect :x="70" :y="q1Y" :width="460" :height="q3Y-q1Y" fill="#d9ecff" stroke="#409EFF" stroke-width="1.5"/>
      <!-- 须线 -->
      <line x1="70" :y1="maxY" x2="70" :y2="q3Y" stroke="#409EFF" stroke-width="1.5"/>
      <line x1="60" :y1="maxY" x2="80" :y2="maxY" stroke="#409EFF" stroke-width="1.5"/>
      <line x1="530" :y1="minY" x2="530" :y2="q1Y" stroke="#409EFF" stroke-width="1.5"/>
      <line x1="520" :y1="minY" x2="540" :y2="minY" stroke="#409EFF" stroke-width="1.5"/>
      <!-- 离群点 -->
      <circle cx="120" cy="40" r="3" fill="#F56C6C"/>
      <circle cx="450" cy="30" r="3" fill="#F56C6C"/>
      <!-- Q1 Q3 标签 -->
      <text x="68" :y="q3Y-4" font-size="10" fill="#303133">Q3</text>
      <text x="68" :y="q1Y+12" font-size="10" fill="#303133">Q1</text>
      <text x="46" :y="minY+4" font-size="10" fill="#303133" text-anchor="end">Min</text>
      <text x="46" :y="maxY+4" font-size="10" fill="#303133" text-anchor="end">Max</text>
    </svg>
    <div class="legend">
      <span class="dot o"></span> 离群点
      <span class="line m"></span> 中位数
    </div>
  </div>
</template>
<script setup>
const maxY = 30, minY = 200, q1Y = 90, q3Y = 170, medianY = 130
</script>
<style scoped>.diag-svg{width:100%;height:auto}.legend{font-size:12px;color:#606266;display:flex;gap:12px;align-items:center;padding:0 16px}.legend .dot.o{display:inline-block;width:8px;height:8px;border-radius:50%;background:#F56C6C;margin-right:4px}.legend .line.m{display:inline-block;width:16px;height:0;border-top:2px dashed #67C23A;margin-right:4px}</style>
