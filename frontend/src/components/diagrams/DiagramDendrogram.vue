<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">凝聚层次聚类树状图（Dendrogram）</text>
      <!-- 距离轴 -->
      <line x1="40" y1="280" x2="540" y2="280" stroke="#909399"/>
      <text x="20" y="284" font-size="10" fill="#606266">距离</text>
      <g v-for="(d, i) in [0, 0.2, 0.4, 0.6, 0.8, 1.0]" :key="i">
        <line :x1="40 + d*500" y1="278" :x2="40 + d*500" y2="282" stroke="#909399"/>
        <text :x="40 + d*500" y="296" text-anchor="middle" font-size="10" fill="#606266">{{ d.toFixed(1) }}</text>
      </g>
      <!-- 剪枝线 -->
      <line x1="40+0.6*500" y1="40" x2="40+0.6*500" y2="280" stroke="#F56C6C" stroke-dasharray="4 4"/>
      <text x="40+0.6*500+4" y="50" font-size="11" fill="#F56C6C">剪枝阈值 = 0.6 → 3 类</text>
      <!-- 节点 -->
      <g v-for="(n, i) in nodes" :key="i">
        <circle :cx="n.x" :cy="n.y" r="4" fill="#409EFF"/>
        <text :x="n.x" :y="n.y+18" text-anchor="middle" font-size="10" fill="#606266">{{ n.label }}</text>
      </g>
      <!-- 横线 -->
      <g v-for="(e, i) in edges" :key="'e'+i">
        <line :x1="e.x1" :y1="e.y1" :x2="e.x2" :y2="e.y2" stroke="#409EFF" stroke-width="1.5"/>
      </g>
    </svg>
    <div class="hint">自底向上：每次合并距离最近的两簇；距离度量可选用 single/complete/average linkage</div>
  </div>
</template>
<script setup>
const nodes = [
  { x: 70, y: 260, label: 'A' }, { x: 100, y: 260, label: 'B' },
  { x: 200, y: 260, label: 'C' }, { x: 250, y: 260, label: 'D' },
  { x: 400, y: 260, label: 'E' }, { x: 460, y: 260, label: 'F' },
  { x: 85, y: 200, label: 'AB' }, { x: 225, y: 200, label: 'CD' },
  { x: 430, y: 200, label: 'EF' },
  { x: 155, y: 130, label: 'ABCD' }, { x: 430, y: 130, label: '—' },
  { x: 290, y: 70, label: 'All' },
]
const edges = [
  {x1:70, y1:260, x2:100, y2:260}, {x1:200,y1:260,x2:250,y2:260},{x1:400,y1:260,x2:460,y2:260},
  {x1:70, y1:260, x2:85, y2:200}, {x1:100,y1:260,x2:85,y2:200},
  {x1:200,y1:260,x2:225,y2:200},{x1:250,y1:260,x2:225,y2:200},
  {x1:400,y1:260,x2:430,y2:200},{x1:460,y1:260,x2:430,y2:200},
  {x1:85, y1:200, x2:155,y2:130},{x1:225,y1:200,x2:155,y2:130},
  {x1:155,y1:130,x2:290,y2:70},{x1:430,y1:200,x2:430,y2:130},
  {x1:430,y1:130,x2:290,y2:70},
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.hint{background:#fdf6ec;padding:6px 10px;border-radius:4px;font-size:12px;color:#b88230;margin-top:8px}</style>
