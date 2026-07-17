<template>
  <div class="diag-box">
    <el-button-group>
      <el-button :type="mode==='forward' ? 'primary' : ''" @click="mode='forward'">前向传播</el-button>
      <el-button :type="mode==='backward' ? 'primary' : ''" @click="mode='backward'">反向传播</el-button>
    </el-button-group>
    <svg viewBox="0 0 560 360" class="diag-svg">
      <text x="280" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#303133">{{ mode==='forward' ? 'Forward Pass：输入→输出' : 'Backward Pass：损失→梯度→权重' }}</text>
      <!-- 层 -->
      <g v-for="(l, li) in layers" :key="'ly'+li" :transform="`translate(${l.x},0)`">
        <text :x="0" y="44" text-anchor="middle" font-size="11" fill="#606266">{{ l.name }}</text>
        <g v-for="(y, ni) in l.neurons" :key="ni">
          <circle cx="0" :cy="y" r="18" :fill="l.color" stroke="#fff" stroke-width="2"/>
          <text x="0" :y="y+4" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">a{{ li }}{{ ni+1 }}</text>
        </g>
        <!-- 连线 -->
        <g v-if="li < layers.length-1">
          <line v-for="(y1, ni) in l.neurons" :key="'l'+li+'-'+ni"
                x1="18" :y1="y1" :x2="layers[li+1].x - 18" :y2="layers[li+1].neurons[ni % layers[li+1].neurons.length]"
                :stroke="mode==='forward' ? '#409EFF' : '#F56C6C'" :stroke-width="mode==='forward' ? 1.5 : 2"
                :stroke-dasharray="mode==='backward' ? '4 3' : 'none'"/>
        </g>
      </g>
      <!-- 箭头 -->
      <g v-if="mode==='forward'">
        <polygon points="540,180 530,176 530,184" fill="#409EFF"/>
        <polygon points="400,180 390,176 390,184" fill="#409EFF"/>
      </g>
      <g v-else>
        <polygon points="40,180 50,176 50,184" fill="#F56C6C"/>
        <polygon points="180,180 170,176 170,184" fill="#F56C6C"/>
        <polygon points="320,180 310,176 310,184" fill="#F56C6C"/>
      </g>
      <!-- 公式 -->
      <text x="280" y="330" text-anchor="middle" font-size="12" fill="#303133">
        <tspan v-if="mode==='forward'">z^(l) = W^(l) a^(l-1) + b^(l)，a^(l) = f(z^(l))</tspan>
        <tspan v-else>δ^(l) = (W^(l))^T δ^(l+1) ⊙ f'(z^(l))；∂L/∂W = δ^(l) (a^(l-1))^T</tspan>
      </text>
    </svg>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const mode = ref('forward')
const layers = [
  { name: '输入', x: 80, color: '#dcdfe6', neurons: [120, 180, 240] },
  { name: '隐藏1', x: 220, color: '#5470c6', neurons: [100, 180, 260] },
  { name: '隐藏2', x: 360, color: '#5470c6', neurons: [140, 220] },
  { name: '输出', x: 500, color: '#67C23A', neurons: [180] },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px;margin-top:8px}</style>
