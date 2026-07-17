<template>
  <div class="diag-box">
    <div class="grid">
      <div></div><div class="h">预测 正</div><div class="h">预测 负</div>
      <div class="v">实际 正</div>
      <div class="cell tp"><div class="v">TP=85</div><div class="l">真正</div></div>
      <div class="cell fn"><div class="v">FN=15</div><div class="l">假负(漏检)</div></div>
      <div class="v">实际 负</div>
      <div class="cell fp"><div class="v">FP=10</div><div class="l">假正(误报)</div></div>
      <div class="cell tn"><div class="v">TN=890</div><div class="l">真负</div></div>
    </div>
    <div class="metrics">
      <div class="m"><span>Accuracy</span><b>{{ acc }}%</b></div>
      <div class="m"><span>Precision</span><b>{{ pre }}%</b></div>
      <div class="m"><span>Recall</span><b>{{ rec }}%</b></div>
      <div class="m"><span>F1</span><b>{{ f1 }}</b></div>
      <div class="m warn"><span>⚠️ 类别不平衡时 Accuracy 失真</span></div>
    </div>
  </div>
</template>
<script setup>
import { computed } from 'vue'
const TP=85, FN=15, FP=10, TN=890
const acc = computed(() => ((TP+TN)/(TP+FN+FP+TN)*100).toFixed(1))
const pre = computed(() => (TP/(TP+FP)*100).toFixed(1))
const rec = computed(() => (TP/(TP+FN)*100).toFixed(1))
const f1 = computed(() => (2*pre.value/100*rec.value/100/(pre.value/100+rec.value/100)).toFixed(2))
</script>
<style scoped>.grid{display:grid;grid-template-columns:80px 1fr 1fr;gap:6px}.h{text-align:center;font-weight:600;color:#606266;padding:6px}.v{display:flex;align-items:center;justify-content:center;font-weight:600;color:#606266;background:#f5f7fa;border-radius:4px}.cell{padding:12px;border-radius:6px;color:#fff;text-align:center}.cell .v{font-size:20px;font-weight:700}.cell .l{font-size:11px;margin-top:2px;background:transparent;color:rgba(255,255,255,.85);justify-content:center}.tp{background:#67C23A}.fn{background:#E6A23C}.fp{background:#F56C6C}.tn{background:#909399}.metrics{margin-top:12px;display:flex;gap:12px;flex-wrap:wrap}.m{padding:8px 12px;background:#f0f9ff;border-radius:6px;font-size:13px;display:flex;flex-direction:column}.m span{color:#606266;font-size:11px}.m b{color:#303133;font-size:16px}.m.warn{background:#fdf6ec;color:#b88230;flex-direction:row;align-items:center}</style>
