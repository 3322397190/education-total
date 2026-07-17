<template>
  <div class="diag-box">
    <el-button-group>
      <el-button :type="step===0 ? 'primary' : ''" @click="step=0">初始</el-button>
      <el-button :type="step===1 ? 'primary' : ''" @click="step=1">指派</el-button>
      <el-button :type="step===2 ? 'primary' : ''" @click="step=2">更新</el-button>
      <el-button :type="step===3 ? 'primary' : ''" @click="step=3">收敛</el-button>
    </el-button-group>
    <svg viewBox="0 0 560 320" class="diag-svg">
      <g v-for="(p, i) in points" :key="i">
        <circle :cx="p.x" :cy="p.y" r="5" :fill="clusterColor(p.cls)"/>
      </g>
      <g v-for="(c, i) in centers" :key="'c'+i">
        <circle :cx="c.x" :cy="c.y" r="12" :fill="clusterColor(i)" stroke="#fff" stroke-width="2"/>
        <text :x="c.x" :y="c.y+4" text-anchor="middle" font-size="10" fill="#fff" font-weight="700">μ{{ i+1 }}</text>
      </g>
      <text x="20" y="300" font-size="11" fill="#606266">SSE = {{ sse.toFixed(2) }}</text>
    </svg>
    <div class="formula">
      <strong>K-Means：</strong>
      \(\min \sum_{k=1}^{K} \sum_{x \in C_k} \|x - \mu_k\|^2\)
      <div class="hint">K 选择不能只看 SSE 拐点（肘部），还需结合轮廓系数、Calinski-Harabasz 指数、业务可解释性</div>
    </div>
  </div>
</template>
<script setup>
import { ref, computed } from 'vue'
const step = ref(2)
// 静态示意
const points = ref([
  {x:80,y:80,cls:0},{x:100,y:120,cls:0},{x:120,y:100,cls:0},
  {x:380,y:60,cls:1},{x:400,y:100,cls:1},{x:420,y:80,cls:1},
  {x:200,y:230,cls:2},{x:230,y:200,cls:2},{x:250,y:240,cls:2},
])
const centers = [
  {x:100, y:100}, {x:400, y:80}, {x:225, y:225}
]
function clusterColor(i) { return ['#5470c6', '#67C23A', '#E6A23C'][i] }
const sse = computed(() => {
  let s = 0
  for (const p of points.value) {
    const c = centers[p.cls]
    s += (p.x-c.x)**2 + (p.y-c.y)**2
  }
  return Math.sqrt(s) / points.value.length
})
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px;margin-top:8px}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}.hint{font-size:12px;color:#606266;margin-top:4px}</style>
