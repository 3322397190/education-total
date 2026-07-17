<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <!-- 坐标 -->
      <line x1="40" y1="280" x2="540" y2="280" stroke="#909399"/>
      <line x1="40" y1="20" x2="40" y2="280" stroke="#909399"/>
      <!-- 数据点 -->
      <g v-for="(p, i) in points" :key="i">
        <circle :cx="p.x" :cy="p.y" r="5" :fill="p.c" opacity="0.7"/>
      </g>
      <!-- 超平面 -->
      <line :x1="80" :y1="280" :x2="500" :y2="40" stroke="#303133" stroke-width="2"/>
      <line :x1="120" :y1="280" :x2="540" :y2="80" stroke="#F56C6C" stroke-dasharray="3 3"/>
      <line :x1="40" :y1="280" :x2="460" :y2="0" stroke="#F56C6C" stroke-dasharray="3 3"/>
      <text x="200" y="80" font-size="13" fill="#F56C6C" font-weight="700">+1 间隔</text>
      <text x="350" y="160" font-size="13" fill="#F56C6C" font-weight="700">-1 间隔</text>
      <text x="240" y="40" font-size="14" fill="#303133" font-weight="700">w·x + b = 0</text>
      <!-- 标记支持向量 -->
      <circle cx="120" cy="280" r="8" fill="none" stroke="#67C23A" stroke-width="2.5"/>
      <circle cx="500" cy="40" r="8" fill="none" stroke="#67C23A" stroke-width="2.5"/>
    </svg>
    <div class="formula">
      <strong>SVM 目标：</strong>
      \(\min \frac{1}{2}\|w\|^2\) s.t. \(y_i(w \cdot x_i + b) \geq 1\)
      <div class="hint">支持向量 = 落在间隔边界上的样本；核函数可将低维不可分问题映射到高维可分</div>
    </div>
  </div>
</template>
<script setup>
// 简化为手工布点
const points = [
  {x:80,y:260,c:'#5470c6'},{x:120,y:280,c:'#5470c6'},{x:160,y:240,c:'#5470c6'},
  {x:200,y:200,c:'#5470c6'},{x:240,y:180,c:'#5470c6'},{x:280,y:160,c:'#5470c6'},
  {x:320,y:130,c:'#F56C6C'},{x:360,y:120,c:'#F56C6C'},{x:400,y:90,c:'#F56C6C'},
  {x:440,y:60,c:'#F56C6C'},{x:480,y:50,c:'#F56C6C'},{x:500,y:40,c:'#F56C6C'},
  {x:60,y:250,c:'#5470c6'},{x:100,y:220,c:'#5470c6'},{x:380,y:140,c:'#F56C6C'},
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.hint{font-size:12px;color:#606266;margin-top:4px}</style>
