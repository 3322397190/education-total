<template>
  <svg viewBox="0 0 560 280" class="diag-svg">
    <defs>
      <linearGradient id="dtt" x1="0" x2="1" y1="0" y2="0">
        <stop offset="0%" stop-color="#409EFF"/><stop offset="100%" stop-color="#67C23A"/>
      </linearGradient>
    </defs>
    <line x1="40" y1="40" x2="520" y2="240" stroke="url(#dtt)" stroke-width="4" stroke-linecap="round"/>
    <circle cx="40" cy="40" r="22" fill="#409EFF" stroke="#fff" stroke-width="3"/>
    <circle cx="180" cy="106" r="22" fill="#5470c6" stroke="#fff" stroke-width="3"/>
    <circle cx="320" cy="170" r="22" fill="#9bbf75" stroke="#fff" stroke-width="3"/>
    <circle cx="520" cy="240" r="22" fill="#67C23A" stroke="#fff" stroke-width="3"/>
    <text x="40" y="80" text-anchor="middle" font-size="12" fill="#303133">原始数据</text>
    <text x="180" y="146" text-anchor="middle" font-size="12" fill="#303133">数据预处理</text>
    <text x="320" y="210" text-anchor="middle" font-size="12" fill="#303133">建模</text>
    <text x="520" y="280" text-anchor="middle" font-size="12" fill="#303133">知识/模式</text>
    <text x="280" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#303133">KDD：数据库中的知识发现</text>
  </svg>
</template>
<style scoped>.diag-svg{width:100%;height:auto}</style>
