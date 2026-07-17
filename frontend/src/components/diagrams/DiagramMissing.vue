<template>
  <div class="diag-box">
    <div class="bar" v-for="(c, i) in cols" :key="i">
      <div class="col-label">{{ c.name }}</div>
      <div class="cells">
        <div v-for="(v, j) in c.values" :key="j" :class="['cell', v === null ? 'miss' : 'ok']"
             :title="`#${j}: ${v === null ? '缺失' : v}`">{{ v === null ? '?' : '█' }}</div>
      </div>
      <div class="miss-rate">缺失率 {{ c.rate }}%</div>
    </div>
    <el-divider/>
    <el-radio-group v-model="strategy" size="small">
      <el-radio-button value="del">删除</el-radio-button>
      <el-radio-button value="mean">均值填充</el-radio-button>
      <el-radio-button value="median">中位数填充</el-radio-button>
      <el-radio-button value="mode">众数填充</el-radio-button>
      <el-radio-button value="model">模型预测填充</el-radio-button>
    </el-radio-group>
    <div class="tip">策略选择应结合缺失机制：完全随机缺失(MCAR) 任何方法都安全；随机缺失(MAR) 可用回归插补；非随机缺失(MNAR) 需引入领域知识或 indicator 变量。</div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const strategy = ref('mean')
const cols = [
  { name: '年龄', rate: 18, values: [22, null, 30, 28, null, 35, 40, null, 27, 31] },
  { name: '收入', rate: 8, values: [5000, 6200, null, 8000, 7500, 9000, null, 11000, 6500, 7200] },
  { name: '满意度', rate: 0, values: [5, 4, 5, 3, 4, 5, 2, 4, 5, 3] },
]
</script>
<style scoped>.bar{display:flex;align-items:center;gap:8px;margin:6px 0}.col-label{width:60px;font-size:12px;color:#606266}.cells{display:flex;flex:1;gap:2px}.cell{width:18px;height:18px;display:flex;align-items:center;justify-content:center;font-size:10px;border-radius:2px}.cell.miss{background:#F56C6C;color:#fff}.cell.ok{background:#67C23A;color:#fff}.miss-rate{font-size:11px;color:#F56C6C;width:80px;text-align:right}.tip{margin-top:8px;padding:8px;background:#fdf6ec;color:#b88230;font-size:12px;border-radius:4px}</style>
