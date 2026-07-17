<template>
  <div class="diag-box">
    <el-radio-group v-model="mode" size="small">
      <el-radio-button value="star">星型模式</el-radio-button>
      <el-radio-button value="snow">雪花模式</el-radio-button>
      <el-radio-button value="cube">OLAP 立方体</el-radio-button>
    </el-radio-group>
    <svg viewBox="0 0 560 320" class="diag-svg">
      <!-- 星型 -->
      <template v-if="mode==='star'">
        <g v-for="(d, i) in starDim" :key="i" :transform="`translate(${d.x},${d.y})`">
          <polygon points="0,-28 26,9 -22,9 22,9 -26,9 0,-28" fill="#5470c6" stroke="#fff"/>
          <text y="6" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">{{ d.name }}</text>
        </g>
        <g transform="translate(280,160)">
          <rect x="-50" y="-22" width="100" height="44" fill="#F56C6C" rx="4"/>
          <text y="6" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">事实表</text>
        </g>
        <line v-for="(d, i) in starDim" :key="'l'+i" :x1="d.x" :y1="d.y" x2="280" y2="160" stroke="#909399" stroke-dasharray="3 3"/>
      </template>
      <!-- 雪花 -->
      <template v-else-if="mode==='snow'">
        <g v-for="(d, i) in snowDim" :key="i" :transform="`translate(${d.x},${d.y})`">
          <rect :x="-36" :y="-18" width="72" height="36" fill="#67C23A" rx="3"/>
          <text y="5" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">{{ d.name }}</text>
        </g>
        <g transform="translate(280,160)">
          <rect x="-50" y="-22" width="100" height="44" fill="#F56C6C" rx="4"/>
          <text y="6" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">事实表</text>
        </g>
        <line v-for="(d, i) in snowDim" :key="'sl'+i" :x1="d.x" :y1="d.y" x2="280" y2="160" stroke="#909399" stroke-dasharray="3 3"/>
      </template>
      <!-- OLAP 立方体 -->
      <template v-else>
        <!-- 3D 立方体投影 -->
        <polygon points="180,80 360,80 420,140 240,140" fill="#5470c6" opacity="0.85"/>
        <polygon points="180,80 180,200 240,260 240,140" fill="#409EFF" opacity="0.85"/>
        <polygon points="240,140 420,140 420,260 240,260" fill="#67C23A" opacity="0.85"/>
        <text x="270" y="115" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">时间</text>
        <text x="120" y="200" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">产品</text>
        <text x="350" y="270" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">地区</text>
        <text x="280" y="300" text-anchor="middle" font-size="13" fill="#303133">OLAP 立方体 = 事实 + 多维维度</text>
      </template>
    </svg>
    <div class="legend">
      <template v-if="mode==='star'">
        <strong>星型：</strong>一个事实表直接连接多个维度表，结构简单、查询路径短
      </template>
      <template v-else-if="mode==='snow'">
        <strong>雪花：</strong>维度表再规范化，减少冗余但增加 JOIN
      </template>
      <template v-else>
        <strong>OLAP 立方体：</strong>支持切片、切块、旋转、钻取等多维分析
      </template>
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const mode = ref('star')
const starDim = [
  { x: 130, y: 60, name: '时间' },
  { x: 430, y: 60, name: '产品' },
  { x: 130, y: 260, name: '地区' },
  { x: 430, y: 260, name: '客户' },
]
const snowDim = [
  { x: 100, y: 60, name: '年' },
  { x: 200, y: 60, name: '月' },
  { x: 380, y: 60, name: '产品类' },
  { x: 480, y: 60, name: '商品名' },
  { x: 100, y: 260, name: '国家' },
  { x: 200, y: 260, name: '省' },
  { x: 380, y: 260, name: '渠道' },
  { x: 480, y: 260, name: '门店' },
]
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px;margin-top:8px}.legend{margin-top:8px;font-size:12px;color:#606266}</style>
