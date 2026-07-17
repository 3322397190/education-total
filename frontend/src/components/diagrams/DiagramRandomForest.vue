<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 300" class="diag-svg">
      <text x="280" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">样本/特征随机采样 → 多棵决策树 → 投票</text>
      <!-- 多棵树 -->
      <g v-for="(t, i) in trees" :key="i" :transform="`translate(${t.x},${t.y})`">
        <rect :x="-30" :y="0" width="60" height="100" fill="#f0f9eb" stroke="#67C23A" rx="4"/>
        <text y="-5" text-anchor="middle" font-size="11" font-weight="700" fill="#67C23A">Tree {{ i+1 }}</text>
        <circle cx="0" cy="20" r="6" fill="#67C23A"/>
        <line x1="-12" y1="35" x2="-15" y2="55" stroke="#67C23A"/>
        <line x1="12" y1="35" x2="15" y2="55" stroke="#67C23A"/>
        <circle cx="-15" cy="60" r="5" fill="#67C23A"/>
        <circle cx="15" cy="60" r="5" fill="#67C23A"/>
        <line x1="-15" y1="65" x2="-15" y2="85" stroke="#67C23A"/>
        <line x1="15" y1="65" x2="15" y2="85" stroke="#67C23A"/>
        <circle cx="-15" cy="92" r="4" fill="#67C23A"/>
        <circle cx="15" cy="92" r="4" fill="#67C23A"/>
      </g>
      <!-- 投票 -->
      <g transform="translate(280,250)">
        <rect x="-80" y="-20" width="160" height="40" fill="#409EFF" rx="20"/>
        <text y="6" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">多数投票 / 平均</text>
      </g>
      <line v-for="(t, i) in trees" :key="'v'+i" :x1="t.x" y1="150" x2="280" y2="230" stroke="#c0c4cc" stroke-dasharray="2 2"/>
    </svg>
    <div class="hint">Bagging 思路：自助采样产生 N 个子集，每个子集训练一棵决策树；最终预测 = 分类投票 / 回归平均</div>
  </div>
</template>
<script setup>
const trees = [
  {x: 80, y: 50}, {x: 180, y: 50}, {x: 280, y: 50},
  {x: 380, y: 50}, {x: 480, y: 50},
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.hint{background:#f0f9eb;padding:6px 10px;border-radius:4px;font-size:12px;color:#67C23A;margin-top:8px}</style>
