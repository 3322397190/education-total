<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 360" class="diag-svg">
      <!-- 决策树节点 -->
      <g v-for="(n, i) in nodes" :key="i" :transform="`translate(${n.x},${n.y})`">
        <rect :x="-50" :y="-20" width="100" height="40" rx="20" :fill="n.color" stroke="#fff" stroke-width="2"/>
        <text y="-2" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">{{ n.label }}</text>
        <text y="14" text-anchor="middle" font-size="10" fill="rgba(255,255,255,.85)">{{ n.detail }}</text>
      </g>
      <line v-for="(e, i) in edges" :key="'e'+i" :x1="e.x1" :y1="e.y1" :x2="e.x2" :y2="e.y2" stroke="#909399" stroke-width="1.5"/>
      <text v-for="(e, i) in edges" :key="'el'+i" :x="e.lx" :y="e.ly" text-anchor="middle" font-size="11" :fill="e.color" font-weight="600">{{ e.label }}</text>
    </svg>
    <div class="formula">
      <strong>三种划分指标：</strong>
      ID3：信息增益 <span class="sep">|</span>
      C4.5：增益率 <span class="sep">|</span>
      CART（Gini 分类 / MSE 回归）
    </div>
  </div>
</template>
<script setup>
const nodes = [
  { x: 280, y: 30, label: '天气?', detail: '根节点', color: '#409EFF' },
  { x: 120, y: 120, label: '湿度?', detail: '≤75%', color: '#5470c6' },
  { x: 440, y: 120, label: '风速?', detail: '强/弱', color: '#5470c6' },
  { x: 60, y: 220, label: '去', detail: 'P=0.92', color: '#67C23A' },
  { x: 200, y: 220, label: '不去', detail: 'N=0.7', color: '#F56C6C' },
  { x: 380, y: 220, label: '不去', detail: 'N=0.8', color: '#F56C6C' },
  { x: 500, y: 220, label: '去', detail: 'P=0.6', color: '#67C23A' },
]
const edges = [
  { x1: 240, y1: 50, x2: 160, y2: 100, lx: 200, ly: 70, label: '晴', color: '#67C23A' },
  { x1: 320, y1: 50, x2: 400, y2: 100, lx: 360, ly: 70, label: '阴/雨', color: '#F56C6C' },
  { x1: 100, y1: 140, x2: 70, y2: 200, lx: 78, ly: 170, label: '低', color: '#67C23A' },
  { x1: 140, y1: 140, x2: 190, y2: 200, lx: 175, ly: 170, label: '高', color: '#F56C6C' },
  { x1: 420, y1: 140, x2: 390, y2: 200, lx: 400, ly: 170, label: '强', color: '#F56C6C' },
  { x1: 460, y1: 140, x2: 490, y2: 200, lx: 478, ly: 170, label: '弱', color: '#67C23A' },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.sep{margin:0 6px;color:#c0c4cc}</style>
