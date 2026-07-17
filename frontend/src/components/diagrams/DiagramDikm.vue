<template>
  <svg :viewBox="`0 0 ${w} ${h}`" class="diag-svg" :style="{maxHeight: h+'px'}">
    <!-- 数据 -> 信息 -> 知识 -> 智慧 四层金字塔 -->
    <defs>
      <linearGradient id="dikw-g1" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0%" stop-color="#409EFF" />
        <stop offset="100%" stop-color="#79bbff" />
      </linearGradient>
      <linearGradient id="dikw-g2" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0%" stop-color="#67C23A" />
        <stop offset="100%" stop-color="#95d475" />
      </linearGradient>
      <linearGradient id="dikw-g3" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0%" stop-color="#E6A23C" />
        <stop offset="100%" stop-color="#eebe77" />
      </linearGradient>
      <linearGradient id="dikw-g4" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0%" stop-color="#F56C6C" />
        <stop offset="100%" stop-color="#f89898" />
      </linearGradient>
    </defs>
    <polygon :points="pyramid(0)" fill="url(#dikw-g1)" stroke="#337ecc" stroke-width="1.5"/>
    <polygon :points="pyramid(1)" fill="url(#dikw-g2)" stroke="#529b2e" stroke-width="1.5"/>
    <polygon :points="pyramid(2)" fill="url(#dikw-g3)" stroke="#b88230" stroke-width="1.5"/>
    <polygon :points="pyramid(3)" fill="url(#dikw-g4)" stroke="#c45656" stroke-width="1.5"/>
    <text v-for="(t, i) in labels" :key="i" :x="w/2" :y="labelY(i)" text-anchor="middle"
          font-size="22" font-weight="700" fill="#fff" style="text-shadow:0 1px 2px rgba(0,0,0,.3)">
      {{ t[0] }}
    </text>
    <text v-for="(t, i) in labels" :key="'e'+i" :x="w/2+90" :y="labelY(i)" text-anchor="start"
          font-size="13" fill="#303133">{{ t[1] }}</text>
    <text v-for="(t, i) in labels" :key="'d'+i" :x="w/2-90" :y="labelY(i)" text-anchor="end"
          font-size="12" fill="#606266">{{ t[2] }}</text>
    <text :x="w/2" :y="h-6" text-anchor="middle" font-size="11" fill="#909399">
      DIKW 金字塔：从数据到智慧的逐级抽象
    </text>
  </svg>
</template>
<script setup>
const w = 560, h = 320
const labels = [
  ['数据 Data', '原始事实', '"张三、25岁"'],
  ['信息 Information', '有上下文', '"张三 25 岁 男"'],
  ['知识 Knowledge', '可应用规律', '"男性平均寿命"'],
  ['智慧 Wisdom', '决策与判断', '"据此调整产品"'],
]
function pyramid(i) {
  // 4 层，宽度由顶到顶 1/8, 3/8, 5/8, 7/8
  const ws = [0.125, 0.375, 0.625, 0.875]
  const half = (w * ws[i]) / 2
  const cx = w / 2
  const top = 30 + i * 65
  const bot = top + 65
  return `${cx},${top} ${cx+half},${bot} ${cx-half},${bot}`
}
function labelY(i) { return 30 + i * 65 + 40 }
</script>
<style scoped>.diag-svg{width:100%;height:auto}</style>
