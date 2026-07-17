<template>
  <div class="diag-box">
    <el-row :gutter="12">
      <el-col :span="12" v-for="d in dist" :key="d.id">
        <el-card shadow="never" class="dist-card">
          <div class="dist-name">{{ d.name }}</div>
          <div class="dist-en">{{ d.en }}</div>
          <div class="dist-formula">\( {{ d.formula }} \)</div>
          <div class="dist-desc">{{ d.desc }}</div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>
<script setup>
const dist = [
  { id: 'eu', name: '欧氏距离', en: 'Euclidean', formula: 'd=\\sqrt{\\sum(x_i-y_i)^2}', desc: '最常用，对量纲敏感' },
  { id: 'ma', name: '曼哈顿距离', en: 'Manhattan', formula: 'd=\\sum|x_i-y_i|', desc: '网格路径，抗噪声好' },
  { id: 'mi', name: '闵可夫斯基', en: 'Minkowski', formula: 'd=(\\sum|x_i-y_i|^p)^{1/p}', desc: 'p=1 曼哈顿，p=2 欧氏，p=∞ 切比雪夫' },
  { id: 'co', name: '余弦相似度', en: 'Cosine', formula: 'cos\\theta=\\frac{x\\cdot y}{||x||\\ ||y||}', desc: '只看方向不看大小，文本常用' },
  { id: 'ja', name: 'Jaccard', en: 'Jaccard', formula: 'J=|A\\cap B|/|A\\cup B|', desc: '集合相似度，0/1 编码可用' },
  { id: 'ha', name: '汉明距离', en: 'Hamming', formula: '\\sum [x_i\\neq y_i]', desc: '同长度串的差异位数' },
]
</script>
<style scoped>.dist-card{height:100%}.dist-name{font-weight:700;color:#303133;font-size:14px}.dist-en{font-size:11px;color:#909399;margin-bottom:6px}.dist-formula{background:#f5f7fa;padding:6px 8px;border-radius:4px;font-family:'Cambria Math',serif;font-size:13px;margin:6px 0;color:#409EFF}.dist-desc{font-size:12px;color:#606266;line-height:1.5}</style>
