<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <line x1="40" y1="20" x2="40" y2="280" stroke="#909399"/>
      <line x1="40" y1="280" x2="540" y2="280" stroke="#909399"/>
      <text x="48" y="30" font-size="11" fill="#606266">x₁</text>
      <text x="540" y="298" font-size="11" fill="#606266">x₂</text>
      <!-- 原点 -->
      <circle cx="180" cy="200" r="3" fill="#606266"/>
      <text x="186" y="198" font-size="10" fill="#606266">均值</text>
      <!-- 原始散点（沿某方向） -->
      <g v-for="(p, i) in points" :key="'p'+i">
        <circle :cx="p.x" :cy="p.y" r="4" fill="#409EFF" opacity="0.5"/>
      </g>
      <!-- PC1 方向 -->
      <line :x1="180-110" :y1="200+80" :x2="180+110" :y2="200-80" stroke="#F56C6C" stroke-width="2"/>
      <text x="290" y="120" font-size="12" fill="#F56C6C" font-weight="700">PC1 (95% 解释)</text>
      <!-- PC2 方向 -->
      <line :x1="180-80" :y1="200-110" :x2="180+80" :y2="200+110" stroke="#67C23A" stroke-width="2"/>
      <text x="260" y="298" font-size="12" fill="#67C23A" font-weight="700">PC2 (3%)</text>
      <!-- 箭头 -->
      <polygon :points="arrow1" fill="#F56C6C"/>
      <polygon :points="arrow2" fill="#67C23A"/>
    </svg>
    <div class="formula">
      <strong>PCA 步骤：</strong>
      1) 中心化 → 2) 计算协方差矩阵 Σ → 3) 特征值分解 → 4) 取前 k 个特征向量
      <div class="hint">投影到 PC1 后维度降低但方差（信息）保留最大。k 取累计解释率 ≥85% 的最小整数</div>
    </div>
  </div>
</template>
<script setup>
const points = [
  {x:200,y:180},{x:220,y:160},{x:240,y:140},{x:160,y:220},
  {x:180,y:200},{x:260,y:120},{x:140,y:240},{x:280,y:100},
  {x:300,y:80},{x:120,y:260},{x:320,y:60}
]
// 箭头
const arrow1 = "290,120 285,135 297,135"
const arrow2 = "260,298 250,290 252,302"
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.formula .hint{font-size:12px;color:#606266;margin-top:4px}</style>
