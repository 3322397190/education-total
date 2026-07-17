<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">Isolation Forest 隔离森林</text>
      <!-- 3 棵 iTree -->
      <g v-for="(t, i) in trees" :key="i" :transform="`translate(${t.x},0)`">
        <line x1="0" y1="50" x2="-30" y2="100" stroke="#303133" stroke-width="1.5"/>
        <line x1="0" y1="50" x2="30" y2="100" stroke="#303133" stroke-width="1.5"/>
        <circle cx="0" cy="50" r="5" fill="#409EFF"/>
        <line x1="-30" y1="100" x2="-40" y2="150" stroke="#303133"/>
        <line x1="-30" y1="100" x2="-20" y2="150" stroke="#303133"/>
        <line x1="30" y1="100" x2="20" y2="150" stroke="#303133"/>
        <line x1="30" y1="100" x2="40" y2="150" stroke="#303133"/>
        <circle cx="-40" cy="155" r="4" fill="#67C23A"/>
        <circle cx="-20" cy="155" r="4" fill="#67C23A"/>
        <circle cx="20" cy="155" r="4" fill="#67C23A"/>
        <circle cx="40" cy="155" r="4" fill="#67C23A"/>
        <text x="0" y="180" text-anchor="middle" font-size="10" fill="#606266">iTree {{ i+1 }}</text>
      </g>
      <!-- 异常 vs 正常 -->
      <g transform="translate(280, 250)">
        <rect x="-110" y="-20" width="100" height="40" fill="#d9ecff" rx="4"/>
        <text x="-60" y="6" text-anchor="middle" font-size="12" fill="#303133">正常：路径长</text>
        <rect x="10" y="-20" width="100" height="40" fill="#fef0f0" rx="4"/>
        <text x="60" y="6" text-anchor="middle" font-size="12" fill="#F56C6C">异常：路径短</text>
      </g>
    </svg>
    <div class="formula">
      <strong>核心思想：</strong>
      异常点"少数且不同"，在随机切分下平均路径更短
      <div class="hint">\( s(x,n) = 2^{-\frac{E[h(x)]}{c(n)}} \) ，c(n) 为路径长归一化常数</div>
    </div>
  </div>
</template>
<script setup>
const trees = [{x:120},{x:280},{x:440}]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.hint{font-size:12px;color:#606266;margin-top:4px}</style>
