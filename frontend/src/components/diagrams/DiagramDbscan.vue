<template>
  <div class="diag-box">
    <el-row :gutter="8">
      <el-col :span="8">
        <div class="param"><label>ε 邻域半径</label><el-slider v-model="eps" :min="10" :max="60" :step="2"/></div>
      </el-col>
      <el-col :span="8">
        <div class="param"><label>MinPts</label><el-slider v-model="minPts" :min="2" :max="8" :step="1"/></div>
      </el-col>
      <el-col :span="8">
        <div class="legend-item">核心点(实心) · 边界点(半实) · 噪声(✗)</div>
      </el-col>
    </el-row>
    <svg viewBox="0 0 560 320" class="diag-svg">
      <g v-for="(p, i) in points" :key="i">
        <circle v-if="p.kind==='core'" :cx="p.x" :cy="p.y" r="6" :fill="p.color"/>
        <circle v-else-if="p.kind==='border'" :cx="p.x" :cy="p.y" r="6" :fill="p.color" opacity="0.5"/>
        <text v-else :x="p.x" :y="p.y+4" text-anchor="middle" font-size="14" fill="#F56C6C" font-weight="700">✗</text>
      </g>
      <text x="20" y="305" font-size="11" fill="#606266">簇 1 (蓝) / 簇 2 (绿) / 噪声 = 错误数据 ❌（DBSCAN 噪声点是"密度稀疏"，需独立处理）</text>
    </svg>
    <div class="formula">
      <strong>DBSCAN：</strong>
      核心点 = ε 邻域内 ≥ MinPts 个点；
      边界点 = 在核心点 ε 内但自身邻域不够；
      噪声 = 既不是核心也不是边界
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const eps = ref(35)
const minPts = ref(3)
// 预定义点位 + 类别
const points = ref([
  {x:120,y:80, kind:'core', color:'#5470c6'},{x:140,y:100,kind:'core',color:'#5470c6'},
  {x:160,y:90, kind:'core', color:'#5470c6'},{x:130,y:120,kind:'border',color:'#5470c6'},
  {x:380,y:80, kind:'core', color:'#67C23A'},{x:400,y:100,kind:'core',color:'#67C23A'},
  {x:420,y:80, kind:'core', color:'#67C23A'},{x:410,y:120,kind:'border',color:'#67C23A'},
  {x:50, y:200, kind:'noise'},
  {x:300,y:240, kind:'noise'},
  {x:180,y:200, kind:'border', color:'#5470c6'},
])
</script>
<style scoped>.diag-svg{width:100%;height:auto;background:#fafbfc;border-radius:6px;margin-top:8px}.param label{display:block;font-size:12px;color:#606266;margin-bottom:4px}.legend-item{font-size:12px;color:#606266;padding:6px 0}.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:13px;color:#303133;margin-top:8px}</style>
