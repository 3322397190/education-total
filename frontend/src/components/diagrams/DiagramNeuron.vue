<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">人工神经元模型</text>
      <!-- 输入 -->
      <g v-for="(x, i) in inputs" :key="'in'+i">
        <circle :cx="60" :cy="70 + i*60" r="22" fill="#dcdfe6" stroke="#909399"/>
        <text x="60" :y="74 + i*60" text-anchor="middle" font-size="12" font-weight="700">x{{ i+1 }}</text>
        <line :x1="82" :y1="70 + i*60" :x2="220" :y2="170" stroke="#909399" stroke-width="1.5"/>
        <text :x="150" :y="120 + i*30" font-size="12" fill="#409EFF" font-weight="700">w{{ i+1 }}</text>
      </g>
      <!-- 求和节点 -->
      <circle cx="240" cy="180" r="34" fill="#409EFF" stroke="#fff" stroke-width="3"/>
      <text x="240" y="178" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">Σ</text>
      <text x="240" y="195" text-anchor="middle" font-size="10" fill="#fff">+b</text>
      <!-- 激活 -->
      <rect x="290" y="160" width="50" height="40" fill="#E6A23C" rx="4"/>
      <text x="315" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">f</text>
      <line x1="274" y1="180" x2="290" y2="180" stroke="#303133" stroke-width="2"/>
      <!-- 输出 -->
      <circle cx="400" cy="180" r="26" fill="#67C23A" stroke="#fff" stroke-width="3"/>
      <text x="400" y="186" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">y</text>
      <line x1="340" y1="180" x2="374" y2="180" stroke="#303133" stroke-width="2"/>
      <!-- 公式 -->
      <text x="60" y="290" font-size="13" fill="#303133">\( y = f\!\left(\sum_i w_i x_i + b\right) \)</text>
      <text x="320" y="290" font-size="11" fill="#606266">f = sigmoid / ReLU / tanh</text>
    </svg>
  </div>
</template>
<script setup>
const inputs = [0,1,2,3]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}</style>
