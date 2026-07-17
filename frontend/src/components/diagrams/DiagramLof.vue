<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">LOF 局部离群因子</text>
      <!-- 簇 -->
      <g v-for="(c, ci) in cluster" :key="'c'+ci" :transform="`translate(${c.x},${c.y})`">
        <circle v-for="(dx, i) in c.dots" :key="i" :cx="dx[0]" :cy="dx[1]" r="4" fill="#5470c6"/>
        <circle cx="0" cy="0" r="35" fill="none" :stroke="c.color" stroke-dasharray="3 3" stroke-width="1.5"/>
      </g>
      <!-- 离群点 -->
      <circle cx="100" cy="240" r="6" fill="#F56C6C" stroke="#fff" stroke-width="2"/>
      <text x="108" y="245" font-size="11" fill="#F56C6C" font-weight="700">LOF=2.8 离群</text>
      <!-- 公式 -->
      <text x="40" y="290" font-size="12" fill="#303133">\( \text{LOF}_k(p) = \frac{1}{|N_k(p)|}\sum_{o \in N_k(p)} \frac{\text{lrd}(o)}{\text{lrd}(p)} \)</text>
      <text x="40" y="310" font-size="11" fill="#606266">LOF ≈ 1 → 与邻域密度一致；&gt;&gt; 1 → 局部离群点</text>
    </svg>
  </div>
</template>
<script setup>
const cluster = [
  { x: 380, y: 100, color: '#67C23A', dots: [[0,0],[10,5],[15,-10],[-5,-15],[20,15],[-10,10],[5,20],[25,-5]] },
  { x: 380, y: 220, color: '#67C23A', dots: [[0,0],[8,3],[12,-8],[-3,-12],[18,12],[-8,8],[4,18],[22,-4]] },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}</style>
