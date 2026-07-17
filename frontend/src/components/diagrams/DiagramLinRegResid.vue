<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <line x1="40" y1="280" x2="540" y2="280" stroke="#909399"/>
      <line x1="40" y1="20" x2="40" y2="280" stroke="#909399"/>
      <!-- 拟合线 y = 0.5x + 30 -->
      <line x1="40" y1="250" x2="540" y2="80" stroke="#409EFF" stroke-width="2.5"/>
      <text x="480" y="80" font-size="12" fill="#409EFF" font-weight="700">y=0.5x+30</text>
      <!-- 数据点 + 残差 -->
      <g v-for="(p, i) in pts" :key="i">
        <line :x1="p.x" :y1="p.y" :x2="p.x" :y2="p.yhat" stroke="#F56C6C" stroke-width="1" stroke-dasharray="2 2"/>
        <circle :cx="p.x" :cy="p.y" r="4" fill="#5470c6"/>
      </g>
      <text x="50" y="40" font-size="13" fill="#303133" font-weight="700">残差 e = y - ŷ</text>
      <text x="50" y="58" font-size="11" fill="#606266">RSS = Σ e² 越接近 0 拟合越好</text>
    </svg>
    <div class="formula">
      <strong>最小二乘：</strong>
      \(\beta = (X^TX)^{-1}X^Ty\)
      <div class="hint">前提：误差独立同分布、零均值、方差齐性、共线性低；不满足时可改用 Ridge / Lasso / 稳健回归</div>
    </div>
  </div>
</template>
<script setup>
const pts = [
  {x:80, y:240, yhat:235}, {x:120, y:220, yhat:215}, {x:160, y:205, yhat:195},
  {x:200, y:175, yhat:175}, {x:240, y:155, yhat:155}, {x:280, y:140, yhat:135},
  {x:320, y:120, yhat:115}, {x:360, y:110, yhat:95}, {x:400, y:80, yhat:75},
  {x:440, y:65, yhat:55}, {x:480, y:40, yhat:35},
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.hint{font-size:12px;color:#606266;margin-top:4px}</style>
