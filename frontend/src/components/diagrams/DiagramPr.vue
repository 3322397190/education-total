<template>
  <div class="diag-box">
    <div ref="chart" class="chart"></div>
    <div class="tip">PR 曲线在类别严重不平衡时比 ROC 更敏感。当正负样本比例 1:100 时，正例提升 1% 可能在 PR 上显著而在 ROC 上几乎不可见。</div>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'
const chart = ref(null)
onMounted(() => {
  const c = echarts.init(chart.value)
  const pr = []
  for (let i=0; i<=20; i++) {
    const r = i/20
    pr.push([r, 1 - Math.pow(r, 0.7) * 0.8])
  }
  c.setOption({
    grid: { left: 50, right: 20, top: 20, bottom: 40 },
    xAxis: { type: 'value', name: 'Recall', max: 1, min: 0 },
    yAxis: { type: 'value', name: 'Precision', max: 1, min: 0 },
    series: [{ type:'line', data: pr, smooth: true, lineStyle:{width:3, color:'#67C23A'}, areaStyle:{color:'rgba(103,194,58,.15)'}, symbol:'none' }]
  })
})
</script>
<style scoped>.chart{width:100%;height:260px}.tip{background:#fdf6ec;padding:8px 10px;border-radius:4px;font-size:12px;color:#b88230;margin-top:8px}</style>
