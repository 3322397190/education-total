<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">FP-Tree 频繁模式树</text>
      <!-- 根 -->
      <rect x="240" y="40" width="80" height="30" fill="#409EFF" rx="4"/>
      <text x="280" y="60" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">Root (null)</text>
      <!-- 1 层 -->
      <line x1="280" y1="70" x2="120" y2="110" stroke="#909399"/>
      <line x1="280" y1="70" x2="280" y2="110" stroke="#909399"/>
      <line x1="280" y1="70" x2="440" y2="110" stroke="#909399"/>
      <rect x="80" y="110" width="80" height="30" fill="#67C23A" rx="4"/>
      <text x="120" y="130" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">A:8</text>
      <rect x="240" y="110" width="80" height="30" fill="#67C23A" rx="4"/>
      <text x="280" y="130" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">B:7</text>
      <rect x="400" y="110" width="80" height="30" fill="#67C23A" rx="4"/>
      <text x="440" y="130" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">C:6</text>
      <!-- 2 层 -->
      <line x1="120" y1="140" x2="80" y2="190" stroke="#909399"/>
      <line x1="120" y1="140" x2="200" y2="190" stroke="#909399"/>
      <line x1="280" y1="140" x2="240" y2="190" stroke="#909399"/>
      <line x1="280" y1="140" x2="320" y2="190" stroke="#909399"/>
      <rect x="40" y="190" width="80" height="30" fill="#5470c6" rx="4"/>
      <text x="80" y="210" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">B:4</text>
      <rect x="160" y="190" width="80" height="30" fill="#5470c6" rx="4"/>
      <text x="200" y="210" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">C:4</text>
      <rect x="200" y="190" width="80" height="30" fill="#E6A23C" rx="4" x-display="none"/>
      <rect x="200" y="190" width="80" height="30" fill="#5470c6" rx="4"/>
      <text x="240" y="210" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">A:3</text>
      <rect x="280" y="190" width="80" height="30" fill="#5470c6" rx="4"/>
      <text x="320" y="210" text-anchor="middle" fill="#fff" font-weight="700" font-size="12">C:3</text>
      <!-- Header table 示意 -->
      <text x="40" y="270" font-size="11" font-weight="700" fill="#303133">Header Table (项 → 链表)</text>
      <g v-for="(h, i) in header" :key="i" :transform="`translate(${40+i*100}, 280)`">
        <rect width="90" height="28" fill="#fdf6ec" stroke="#E6A23C"/>
        <text x="45" y="18" text-anchor="middle" font-size="11" fill="#b88230">{{ h.item }}: {{ h.count }}</text>
      </g>
    </svg>
    <div class="hint">FP-Growth：构建 FP-Tree (2 次扫描) → 递归挖掘条件模式基 → 无需生成候选集，比 Apriori 快一个数量级</div>
  </div>
</template>
<script setup>
const header = [
  { item: 'A', count: 8 }, { item: 'B', count: 7 }, { item: 'C', count: 6 }, { item: 'D', count: 3 }, { item: 'E', count: 2 }
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.hint{background:#fdf6ec;padding:6px 10px;border-radius:4px;font-size:12px;color:#b88230;margin-top:8px}</style>
