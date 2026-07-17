<template>
  <div class="diag-box">
    <div class="formula">\( \text{TF-IDF}(t, d) = \text{TF}(t,d) \times \log\frac{N}{\text{DF}(t)+1} \)</div>
    <el-table :data="rows" size="small" border>
      <el-table-column prop="term" label="词项 t" width="100"/>
      <el-table-column prop="tf" label="TF (在 d₁)" width="120"/>
      <el-table-column prop="df" label="DF (文档频率)" width="120"/>
      <el-table-column label="IDF"/>
      <el-table-column label="TF-IDF">
        <template #default="{row}">{{ (row.tf * Math.log(3/(row.df)+1)).toFixed(3) }}</template>
      </el-table-column>
    </el-table>
    <div class="hint">N = 语料总文档数；DF(t) = 含词 t 的文档数；IDF 抑制常见词，提升稀有但有区分度的词权重</div>
  </div>
</template>
<script setup>
const rows = [
  { term: '数据', tf: 0.15, df: 3 },
  { term: '挖掘', tf: 0.10, df: 2 },
  { term: '算法', tf: 0.08, df: 2 },
  { term: '的',   tf: 0.20, df: 3 },
  { term: '支持向量机', tf: 0.05, df: 1 },
]
</script>
<style scoped>.formula{background:#f0f9ff;padding:8px 12px;border-radius:4px;font-size:14px;color:#303133;margin-bottom:10px}.hint{background:#fdf6ec;padding:6px 10px;border-radius:4px;font-size:12px;color:#b88230;margin-top:8px}</style>
