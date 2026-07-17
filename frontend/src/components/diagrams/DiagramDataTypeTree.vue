<template>
  <svg viewBox="0 0 560 300" class="diag-svg">
    <g :transform="`translate(${rootX},30)`">
      <circle r="34" fill="#409EFF"/><text y="6" text-anchor="middle" fill="#fff" font-size="14" font-weight="700">数据</text>
    </g>
    <line v-for="(c, i) in children" :key="'l'+i" :x1="rootX" :y1="64" :x2="c.x" :y2="c.y" stroke="#c0c4cc" stroke-width="1.5"/>
    <g v-for="(c, i) in children" :key="'n'+i" :transform="`translate(${c.x},${c.y})`">
      <rect :x="-55" :y="-22" width="110" height="44" rx="6" :fill="c.color" stroke="#fff" stroke-width="2"/>
      <text y="-3" text-anchor="middle" fill="#fff" font-size="13" font-weight="600">{{ c.label }}</text>
      <text y="14" text-anchor="middle" fill="#fff" font-size="11">{{ c.en }}</text>
    </g>
  </svg>
</template>
<script setup>
const rootX = 280
const children = [
  { x: 100, y: 140, label: '结构化', en: 'Structured', color: '#67C23A' },
  { x: 250, y: 140, label: '半结构化', en: 'Semi', color: '#E6A23C' },
  { x: 400, y: 140, label: '非结构化', en: 'Unstructured', color: '#F56C6C' },
  // 第二层
  { x: 60, y: 230, label: '数值/类别', en: 'Num/Cat', color: '#85ce61' },
  { x: 140, y: 230, label: '序列/时间', en: 'Time', color: '#85ce61' },
  { x: 220, y: 230, label: 'JSON/XML', en: 'JSON', color: '#eebe77' },
  { x: 300, y: 230, label: '图/网', en: 'Graph', color: '#eebe77' },
  { x: 380, y: 230, label: '文本', en: 'Text', color: '#f89898' },
  { x: 460, y: 230, label: '图像/音视频', en: 'Media', color: '#f89898' },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto}</style>
