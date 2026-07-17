<template>
  <div class="diag-box">
    <div class="step" v-for="(s, i) in steps" :key="i">
      <div class="dot">{{ i+1 }}</div>
      <div class="text">
        <div class="t1">{{ s[0] }}</div>
        <div class="t2">{{ s[1] }}</div>
      </div>
      <div v-if="i < steps.length-1" class="arrow">→</div>
    </div>
    <div class="loop">↑<br><span>循环迭代</span></div>
  </div>
</template>
<script setup>
const steps = [
  ['业务理解', '明确目标与数据'],
  ['数据理解', '采集、探索数据'],
  ['数据准备', '清洗、特征工程'],
  ['建模', '选择模型并训练'],
  ['评估', '用指标评估效果'],
  ['部署', '上线并监控'],
]
</script>
<style scoped>
.diag-box{position:relative;display:flex;flex-direction:column;gap:8px;padding:12px}
.step{display:flex;align-items:center;gap:10px;background:#f5f7fa;padding:10px 12px;border-radius:6px;border:1px solid #ebeef5}
.dot{width:28px;height:28px;border-radius:50%;background:#409EFF;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;flex-shrink:0}
.text{flex:1}.t1{font-weight:600;color:#303133}.t2{font-size:12px;color:#606266;margin-top:2px}
.arrow{color:#909399;font-size:18px;margin:0 8px}
.loop{position:absolute;right:6px;top:50%;transform:translateY(-50%);text-align:center;font-size:11px;color:#67C23A;writing-mode:vertical-rl;line-height:1.4;border:1px dashed #67C23A;border-radius:6px;padding:8px 4px;background:#f0f9eb}
</style>
