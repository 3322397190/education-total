<template>
  <div class="diag-box">
    <svg viewBox="0 0 560 320" class="diag-svg">
      <!-- 顶部：数据源 -->
      <text x="20" y="20" font-size="11" font-weight="600" fill="#303133">数据源</text>
      <rect x="20" y="28" width="100" height="40" fill="#dcdfe6" rx="4"/>
      <text x="70" y="52" text-anchor="middle" font-size="12">业务库</text>
      <rect x="140" y="28" width="100" height="40" fill="#dcdfe6" rx="4"/>
      <text x="190" y="52" text-anchor="middle" font-size="12">外部数据</text>
      <rect x="260" y="28" width="100" height="40" fill="#dcdfe6" rx="4"/>
      <text x="310" y="52" text-anchor="middle" font-size="12">日志/IoT</text>
      <!-- 中间：ETL -->
      <rect x="120" y="100" width="320" height="40" fill="#E6A23C" rx="4"/>
      <text x="280" y="125" text-anchor="middle" font-size="14" fill="#fff" font-weight="700">ETL：抽取 → 转换 → 加载</text>
      <line x1="70" y1="68" x2="180" y2="100" stroke="#909399"/>
      <line x1="190" y1="68" x2="280" y2="100" stroke="#909399"/>
      <line x1="310" y1="68" x2="380" y2="100" stroke="#909399"/>
      <!-- 数据仓库 -->
      <rect x="120" y="170" width="320" height="50" fill="#409EFF" rx="4"/>
      <text x="280" y="195" text-anchor="middle" font-size="14" fill="#fff" font-weight="700">数据仓库 Data Warehouse</text>
      <text x="280" y="212" text-anchor="middle" font-size="10" fill="#dceaff">面向主题/集成/非易失性/随时间变化</text>
      <!-- 下面：OLAP 引擎 + 应用 -->
      <rect x="40" y="250" width="160" height="50" fill="#67C23A" rx="4"/>
      <text x="120" y="275" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">OLAP 服务器</text>
      <text x="120" y="290" text-anchor="middle" font-size="10" fill="#d8eed0">MOLAP/ROLAP/HOLAP</text>
      <rect x="220" y="250" width="160" height="50" fill="#5470c6" rx="4"/>
      <text x="300" y="275" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">OLTP / 报表</text>
      <rect x="400" y="250" width="140" height="50" fill="#F56C6C" rx="4"/>
      <text x="470" y="275" text-anchor="middle" font-size="12" fill="#fff" font-weight="700">数据挖掘</text>
      <line x1="220" y1="195" x2="120" y2="250" stroke="#909399"/>
      <line x1="280" y1="220" x2="300" y2="250" stroke="#909399"/>
      <line x1="380" y1="195" x2="470" y2="250" stroke="#909399"/>
    </svg>
  </div>
</template>
<style scoped>.diag-svg{width:100%;height:auto}</style>
