<template>
  <div class="diag-box">
    <div ref="chart" class="chart"></div>
    <div class="legend">
      <strong>AUC = {{ auc.toFixed(3) }}</strong>
      <span :class="['badge', aucLevel]">{{ aucLabel }}</span>
    </div>
  </div>
</template>
<script setup>
import { ref, onMounted, computed } from 'vue'
import * as echarts from 'echarts'
const chart = ref(null)
const auc = ref(0.92)
const points = computed(() => {
  // 模拟 ROC 曲线
  const pts = [[0,0]]
  for (let i=1; i<=20; i++) {
    const fpr = i/20
    const tpr = 1 - Math.pow(1-fpr, 3) * (1-auc.value)
    pts.push([fpr, Math.min(0.99, Math.max(pts[pts.length-1][1], tpr))])
  }
  pts.push([1,1])
  return pts
})
const aucLevel = computed(() => auc.value > 0.9 ? 'good' : auc.value > 0.7 ? 'ok' : 'bad')
const aucLabel = computed(() => auc.value > 0.9 ? '优秀' : auc.value > 0.7 ? '可接受' : '需改进')
onMounted(() => {
  const c = echarts.init(chart.value)
  c.setOption({
    grid: { left: 50, right: 20, top: 20, bottom: 40 },
    xAxis: { type: 'value', name: 'FPR', max: 1, min: 0 },
    yAxis: { type: 'value', name: 'TPR', max: 1, min: 0 },
    series: [
      { type: 'line', data: points.value, smooth: true, lineStyle: { width: 3, color: '#409EFF' }, areaStyle: { color: 'rgba(64,158,255,.15)' }, symbol: 'none', name: 'ROC' },
      { type: 'line', data: [[0,0],[1,1]], lineStyle: { type: 'dashed', color: '#909399' }, symbol: 'none', name: '随机' }
    ]
  })
})
</script>
<style scoped>.chart{width:100%;height:280px}.legend{margin-top:8px;display:flex;align-items:center;gap:8px;font-size:13px}.badge{padding:2px 8px;border-radius:10px;font-size:12px;color:#fff}.badge.good{background:#67C23A}.badge.ok{background:#E6A23C}.badge.bad{background:#F56C6C}</style>
