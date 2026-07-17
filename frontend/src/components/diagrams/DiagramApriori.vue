<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">Apriori 项集格（自下而上：先验剪枝）</text>
      <!-- L1 -->
      <g v-for="(it, i) in l1" :key="i" :transform="`translate(${50+i*100}, 70)`">
        <circle r="20" fill="#67C23A"/>
        <text y="4" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">{{ it }}</text>
        <text :y="40" text-anchor="middle" font-size="10" fill="#606266">支持度 {{ sup[i] }}</text>
      </g>
      <!-- L2 -->
      <g v-for="(pair, i) in l2" :key="'p'+i" :transform="`translate(${100+i*120}, 170)`">
        <circle cx="-20" r="18" fill="#5470c6"/>
        <text x="-20" y="4" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">{{ pair[0] }}</text>
        <circle cx="20" r="18" fill="#5470c6"/>
        <text x="20" y="4" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">{{ pair[1] }}</text>
        <text :y="40" text-anchor="middle" font-size="10" fill="#606266">置信度 {{ conf[i] }}</text>
      </g>
      <!-- L3 -->
      <g transform="translate(280, 270)">
        <circle cx="-30" r="18" fill="#E6A23C"/><text x="-30" y="4" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">A</text>
        <circle cx="0" r="18" fill="#E6A23C"/><text x="0" y="4" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">B</text>
        <circle cx="30" r="18" fill="#E6A23C"/><text x="30" y="4" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">C</text>
        <text y="50" text-anchor="middle" font-size="10" fill="#606266">频繁 3-项集</text>
      </g>
      <!-- 连接线 -->
      <line x1="50" y1="90" x2="80" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
      <line x1="150" y1="90" x2="80" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
      <line x1="150" y1="90" x2="220" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
      <line x1="250" y1="90" x2="220" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
      <line x1="250" y1="90" x2="340" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
      <line x1="350" y1="90" x2="340" y2="150" stroke="#c0c4cc" stroke-dasharray="2 2"/>
    </svg>
    <div class="formula">
      <strong>Apriori 性质：</strong>
      若项集 X 不频繁，则其任何超集也不频繁（向下封闭）
      <div class="hint">support(A∪B) ≥ min_sup；confidence(A⇒B) = support(A∪B)/support(A) ≥ min_conf；Lift &gt; 1 表示正相关</div>
    </div>
  </div>
</template>
<script setup>
const l1 = ['A', 'B', 'C', 'D', 'E']
const sup = [0.8, 0.6, 0.5, 0.3, 0.2]
const l2 = [['A','B'], ['A','C'], ['B','C']]
const conf = [0.9, 0.7, 0.6]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9eb;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.hint{font-size:12px;color:#67C23A;margin-top:4px}</style>
