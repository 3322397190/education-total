<template>
  <div class="code-workspace">
    <!-- 工具栏 -->
    <div class="ws-toolbar">
      <div class="ws-toolbar-left">
        <el-button-group>
          <el-button type="primary" :loading="running" @click="onRun">
            <el-icon><VideoPlay /></el-icon>
            <span class="btn-text">运行 (Ctrl+Enter)</span>
          </el-button>
          <el-button :disabled="running" @click="onReset">
            <el-icon><RefreshRight /></el-icon>
            <span class="btn-text">重置</span>
          </el-button>
          <el-button :disabled="running" @click="$emit('save-code')">
            <el-icon><DocumentCopy /></el-icon>
            <span class="btn-text">保存</span>
          </el-button>
        </el-button-group>
        <el-button-group class="ml-8">
          <el-button @click="onRunAndNext" :disabled="!canRunAndNext" :loading="running">
            <el-icon><DArrowRight /></el-icon>
            <span class="btn-text">运行并下一步 (Shift+Enter)</span>
          </el-button>
        </el-button-group>
      </div>
      <div class="ws-toolbar-right">
        <el-button-group>
          <el-button size="small" @click="changeFontSize(-1)" :disabled="fontSize <= 12">
            <el-icon><Minus /></el-icon>
          </el-button>
          <el-button size="small">
            <span class="font-size-text">{{ fontSize }}px</span>
          </el-button>
          <el-button size="small" @click="changeFontSize(1)" :disabled="fontSize >= 24">
            <el-icon><Plus /></el-icon>
          </el-button>
        </el-button-group>
        <el-button-group class="ml-8">
          <el-button size="small" @click="toggleFullscreen" :title="fullscreen ? '退出全屏' : '全屏编辑'">
            <el-icon><FullScreen v-if="!fullscreen" /><Aim v-else /></el-icon>
          </el-button>
        </el-button-group>
      </div>
    </div>

    <!-- Monaco 编辑器容器 -->
    <div ref="editorContainer" class="monaco-container" :class="{ 'is-fullscreen': fullscreen }" />

    <!-- 评测与结果区 -->
    <div v-if="lastResult" class="result-section">
      <!-- 评测结果条 -->
      <div class="eval-bar" :class="lastResult.passed ? 'eval-pass' : 'eval-fail'">
        <div class="eval-left">
          <el-icon :size="20">
            <CircleCheckFilled v-if="lastResult.passed" />
            <CircleCloseFilled v-else />
          </el-icon>
          <span class="eval-text">
            <template v-if="lastResult.passed">
              <strong>通过！</strong>
              获得 {{ lastResult.score }} / {{ lastResult.maxScore }} 分
            </template>
            <template v-else>
              <strong>未通过</strong>
              <span v-if="lastResult.score > 0">已获得 {{ lastResult.score }} 分</span>
            </template>
          </span>
        </div>
        <div class="eval-right">
          <span class="eval-time">
            <el-icon><Clock /></el-icon>
            {{ lastResult.sandbox?.executionTime || 0 }}s
          </span>
          <el-button
            v-if="!lastResult.passed && lastResult.sandbox?.errorLine"
            size="small"
            type="warning"
            @click="jumpToErrorLine"
          >
            <el-icon><Aim /></el-icon>
            帮我定位
          </el-button>
          <el-button
            v-if="lastResult.passed && canRunAndNext"
            size="small"
            type="primary"
            @click="onRunAndNext"
          >
            下一步 <el-icon><DArrowRight /></el-icon>
          </el-button>
        </div>
      </div>

      <!-- 反馈信息 -->
      <el-alert
        v-if="lastResult.feedback"
        :title="lastResult.passed ? '🎉 步骤通过' : '反馈信息'"
        :type="lastResult.passed ? 'success' : 'error'"
        :closable="false"
        class="feedback-alert"
      >
        <div style="line-height: 1.7; margin-top: 4px;">{{ lastResult.feedback }}</div>
      </el-alert>

      <!-- 错误信息区 -->
      <el-card v-if="!lastResult.sandbox?.success && (lastResult.sandbox?.errorMessage || lastResult.sandbox?.stderr)" shadow="never" class="error-card">
        <template #header>
          <div class="card-header">
            <span>
              <el-icon color="#F56C6C"><Warning /></el-icon>
              {{ lastResult.sandbox?.errorType || '运行错误' }}
              <el-tag v-if="lastResult.sandbox?.errorLine" size="small" type="danger" effect="plain" style="margin-left: 6px;">
                第 {{ lastResult.sandbox.errorLine }} 行
              </el-tag>
            </span>
          </div>
        </template>
        <pre class="error-trace"><code>{{ lastResult.sandbox?.errorMessage || lastResult.sandbox?.stderr }}</code></pre>
        <div v-if="lastResult.staticCheck?.feedback" class="static-feedback">
          <strong>静态检查：</strong>{{ lastResult.staticCheck.feedback }}
        </div>
      </el-card>

      <!-- 三个 Tab：输出 / 变量 / 图表 -->
      <el-tabs v-model="activeTab" class="result-tabs">
        <el-tab-pane label="运行输出" name="stdout">
          <div v-if="lastResult.sandbox?.stdout" class="output-pane">
            <pre class="output-pre"><code>{{ lastResult.sandbox.stdout }}</code></pre>
          </div>
          <el-empty v-else description="无 stdout 输出" :image-size="60" />
        </el-tab-pane>

        <el-tab-pane :label="`变量 (${lastResult.variables?.length || 0})`" name="vars">
          <div v-if="lastResult.variables && lastResult.variables.length" class="vars-pane">
            <el-table :data="lastResult.variables" stripe size="small" max-height="320">
              <el-table-column prop="name" label="变量名" width="120" />
              <el-table-column prop="type" label="类型" width="160">
                <template #default="{ row }">
                  <el-tag size="small" :type="getTypeTagType(row.type)">{{ row.type }}</el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="shape" label="形状" width="120" />
              <el-table-column label="示例值">
                <template #default="{ row }">
                  <div v-if="isDataFrameVar(row)" class="var-detail">
                    <div class="var-sample">{{ formatSample(row.sample) }}</div>
                  </div>
                  <div v-else class="var-sample">{{ formatSample(row.sample) }}</div>
                </template>
              </el-table-column>
            </el-table>

            <!-- DataFrame 详细表格预览 -->
            <div v-if="lastResult.dataframes && lastResult.dataframes.length" class="df-list">
              <h4 class="df-section-title">
                <el-icon color="#409EFF"><DataLine /></el-icon>
                DataFrame 预览
              </h4>
              <div v-for="(df, i) in lastResult.dataframes" :key="i" class="df-card">
                <div class="df-header">
                  <strong>{{ df.name }}</strong>
                  <el-tag size="small" type="info">{{ df.shape[0] }} 行 × {{ df.shape[1] }} 列</el-tag>
                </div>
                <el-table :data="df.preview" size="small" max-height="220" stripe border>
                  <el-table-column
                    v-for="(col, ci) in df.columns"
                    :key="ci"
                    :prop="String(ci)"
                    :label="col"
                    min-width="80"
                  >
                    <template #default="{ row }">
                      <span>{{ row[ci] }}</span>
                    </template>
                  </el-table-column>
                </el-table>
                <div v-if="df.shape[0] > df.preview.length" class="df-footer">
                  仅显示前 {{ df.preview.length }} 行，共 {{ df.shape[0] }} 行
                </div>
              </div>
            </div>
          </div>
          <el-empty v-else description="运行后无变量" :image-size="60" />
        </el-tab-pane>

        <el-tab-pane :label="`图表 (${lastResult.charts?.length || 0})`" name="charts">
          <div v-if="lastResult.charts && lastResult.charts.length" class="charts-pane">
            <div v-for="(chart, i) in lastResult.charts" :key="i" class="chart-card">
              <div class="chart-header">
                <strong>{{ chart.title || `图表 ${i + 1}` }}</strong>
                <el-button-group size="small">
                  <el-button @click="zoomChart(chart)">
                    <el-icon><ZoomIn /></el-icon>
                    放大
                  </el-button>
                  <el-button @click="downloadChart(chart)">
                    <el-icon><Download /></el-icon>
                    下载
                  </el-button>
                </el-button-group>
              </div>
              <img :src="`data:image/${chart.format || 'png'};base64,${chart.data}`" :alt="chart.title" class="chart-img" />
            </div>
          </div>
          <el-empty v-else description="本次运行未生成图表" :image-size="60">
            <p style="color: #909399; font-size: 12px;">提示：在代码中使用 matplotlib 即可生成图表</p>
          </el-empty>
        </el-tab-pane>
      </el-tabs>
    </div>

    <!-- 图表放大对话框 -->
    <el-dialog v-model="chartDialogVisible" :title="zoomedChart?.title" width="80%" top="5vh">
      <div style="text-align: center;">
        <img
          v-if="zoomedChart"
          :src="`data:image/${zoomedChart.format || 'png'};base64,${zoomedChart.data}`"
          :alt="zoomedChart.title"
          style="max-width: 100%; max-height: 70vh; object-fit: contain;"
        />
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, watch, onMounted, onBeforeUnmount, nextTick, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { loadMonaco, highlightErrorLines } from '../../utils/monacoLoader'

const props = defineProps({
  modelValue: { type: String, default: '' },
  starterCode: { type: String, default: '' },
  lastResult: { type: Object, default: null },
  running: { type: Boolean, default: false },
  readOnly: { type: Boolean, default: false },
  canRunAndNext: { type: Boolean, default: true },
})
const emit = defineEmits(['update:modelValue', 'run', 'reset', 'save-code', 'run-and-next'])

const editorContainer = ref(null)
const activeTab = ref('stdout')
const fontSize = ref(14)
const fullscreen = ref(false)
let editor = null
let monaco = null

const chartDialogVisible = ref(false)
const zoomedChart = ref(null)

onMounted(async () => {
  try {
    monaco = await loadMonaco()
  } catch (e) {
    ElMessage.error('代码编辑器加载失败：' + (e?.message || 'CDN 不可达'))
    return
  }
  await nextTick()
  if (!editorContainer.value) return
  editor = monaco.editor.create(editorContainer.value, {
    value: props.modelValue || props.starterCode || '',
    language: 'python',
    theme: 'vs-dark',
    fontSize: fontSize.value,
    automaticLayout: true,
    minimap: { enabled: false },
    scrollBeyondLastLine: false,
    lineNumbers: 'on',
    tabSize: 4,
    insertSpaces: true,
    readOnly: props.readOnly,
    wordWrap: 'on',
    fontFamily: '"Cascadia Code", "Fira Code", "Consolas", monospace',
    bracketPairColorization: { enabled: true },
    suggestOnTriggerCharacters: true,
    quickSuggestions: true,
    folding: true,
    renderLineHighlight: 'all',
    scrollbar: {
      verticalScrollbarSize: 8,
      horizontalScrollbarSize: 8,
    },
  })
  editor.onDidChangeModelContent(() => {
    emit('update:modelValue', editor.getValue())
  })
  // 快捷键
  editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => emit('run'))
  editor.addCommand(
    monaco.KeyMod.CtrlCmd | monaco.KeyMod.Shift | monaco.KeyCode.Enter,
    () => emit('run-and-next')
  )
})

onBeforeUnmount(() => {
  if (editor) {
    editor.dispose()
    editor = null
  }
})

// 监听外部 modelValue 变化（不要无限循环）
watch(() => props.modelValue, (newVal) => {
  if (editor && newVal !== undefined && newVal !== editor.getValue()) {
    const pos = editor.getPosition()
    editor.setValue(newVal || '')
    if (pos) editor.setPosition(pos)
  }
})

// 监听运行结果中的错误行
watch(() => props.lastResult, (r) => {
  if (editor && monaco && r) {
    if (r.sandbox?.errorLine) {
      highlightErrorLines(monaco, editor, [r.sandbox.errorLine])
      // 自动滚动到错误行
      editor.revealLineInCenter(r.sandbox.errorLine)
    } else {
      highlightErrorLines(monaco, editor, [])
    }
  }
}, { deep: true })

function changeFontSize(delta) {
  fontSize.value = Math.max(12, Math.min(24, fontSize.value + delta))
  if (editor) editor.updateOptions({ fontSize: fontSize.value })
}

function toggleFullscreen() {
  fullscreen.value = !fullscreen.value
}

function onRun() {
  emit('run')
}
function onReset() {
  emit('reset')
}
function onRunAndNext() {
  emit('run-and-next')
}

function jumpToErrorLine() {
  if (!editor || !props.lastResult?.sandbox?.errorLine) return
  editor.revealLineInCenter(props.lastResult.sandbox.errorLine)
  editor.setPosition({ lineNumber: props.lastResult.sandbox.errorLine, column: 1 })
  editor.focus()
}

function getTypeTagType(type) {
  if (type === 'DataFrame') return 'primary'
  if (type === 'ndarray') return 'warning'
  if (type === 'Series') return 'success'
  if (type?.endsWith('Classifier') || type?.endsWith('Regressor')) return 'danger'
  return 'info'
}

function isDataFrameVar(row) {
  return row.type === 'DataFrame'
}

function formatSample(sample) {
  if (sample == null) return ''
  if (typeof sample === 'string') return sample
  if (Array.isArray(sample)) {
    if (sample.length > 8) {
      return `[${sample.slice(0, 8).join(', ')}, ... 共 ${sample.length} 项]`
    }
    return JSON.stringify(sample)
  }
  if (typeof sample === 'object') {
    const keys = Object.keys(sample).slice(0, 4)
    const items = keys.map(k => `${k}: ${sample[k]}`).join(', ')
    return `{${items}${Object.keys(sample).length > 4 ? ', ...' : ''}}`
  }
  return String(sample)
}

function zoomChart(chart) {
  zoomedChart.value = chart
  chartDialogVisible.value = true
}

function downloadChart(chart) {
  try {
    const a = document.createElement('a')
    a.href = `data:image/${chart.format || 'png'};base64,${chart.data}`
    a.download = `${chart.name || 'chart'}.${chart.format || 'png'}`
    a.click()
  } catch (e) {
    ElMessage.error('下载失败: ' + e.message)
  }
}

// 暴露方法给父组件
defineExpose({
  getEditor: () => editor,
  setValue: (v) => editor?.setValue(v),
  focus: () => editor?.focus(),
  insertText: (text) => {
    if (editor) {
      const sel = editor.getSelection()
      if (sel) editor.executeEdits('insert', [{ range: sel, text }])
    }
  },
})
</script>

<style scoped>
.code-workspace {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: #1e1e1e;
  color: #d4d4d4;
}

.ws-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  background: #252526;
  border-bottom: 1px solid #333;
  flex-shrink: 0;
  flex-wrap: wrap;
  gap: 8px;
}

.ws-toolbar-left,
.ws-toolbar-right {
  display: flex;
  align-items: center;
  gap: 6px;
}

.ml-8 {
  margin-left: 8px;
}

.btn-text {
  margin-left: 2px;
}

.font-size-text {
  font-size: 12px;
  min-width: 38px;
  text-align: center;
  display: inline-block;
}

.monaco-container {
  flex: 1;
  min-height: 280px;
  position: relative;
}

.monaco-container.is-fullscreen {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: #1e1e1e;
}

/* Monaco 内部覆盖 */
:deep(.monaco-editor) {
  padding-top: 4px;
}

:deep(.error-line) {
  background: rgba(245, 108, 108, 0.18);
  border-left: 3px solid #f56c6c;
}

:deep(.error-glyph::before) {
  content: '⚠';
  color: #f56c6c;
  font-size: 12px;
  margin-left: 4px;
}

:deep(.protected-region) {
  background: rgba(103, 194, 58, 0.08);
  border-left: 2px solid #67c23a;
}

:deep(.protected-margin) {
  background: #67c23a;
  width: 3px !important;
}

.result-section {
  background: #fff;
  color: #303133;
  border-top: 1px solid #333;
  max-height: 50%;
  overflow-y: auto;
  flex-shrink: 0;
}

.eval-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  margin: 12px 12px 0;
  border-radius: 8px;
  font-size: 14px;
}

.eval-bar.eval-pass {
  background: linear-gradient(135deg, #f0f9eb, #e1f3d8);
  color: #67C23A;
  border: 1px solid #b3e19d;
}

.eval-bar.eval-fail {
  background: linear-gradient(135deg, #fef0f0, #fde2e2);
  color: #F56C6C;
  border: 1px solid #fab6b6;
}

.eval-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.eval-text {
  font-size: 14px;
}

.eval-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.eval-time {
  font-size: 12px;
  display: flex;
  align-items: center;
  gap: 4px;
  color: #909399;
}

.feedback-alert {
  margin: 10px 12px 0;
}

.error-card {
  margin: 10px 12px 0;
  border: 1px solid #fbc4c4;
  border-radius: 8px;
}

.card-header {
  display: flex;
  align-items: center;
  font-size: 14px;
  font-weight: 600;
}

.card-header span {
  display: flex;
  align-items: center;
  gap: 6px;
}

.error-trace {
  background: #fef0f0;
  color: #c45656;
  padding: 10px 12px;
  border-radius: 6px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 12px;
  line-height: 1.5;
  max-height: 200px;
  overflow: auto;
  white-space: pre-wrap;
  word-break: break-all;
  margin: 0;
}

.static-feedback {
  margin-top: 8px;
  font-size: 13px;
  color: #606266;
  line-height: 1.6;
  padding: 6px 10px;
  background: #f5f7fa;
  border-radius: 4px;
}

.result-tabs {
  margin: 12px 0 0;
  padding: 0 12px;
}

:deep(.result-tabs .el-tabs__nav-wrap::after) {
  background: #e4e7ed;
}

:deep(.result-tabs .el-tabs__item) {
  color: #606266;
  font-size: 13px;
}

:deep(.result-tabs .el-tabs__item.is-active) {
  color: #409EFF;
  font-weight: 600;
}

.output-pane {
  padding: 0 0 12px;
}

.output-pre {
  background: #1e1e1e;
  color: #d4d4d4;
  padding: 12px;
  border-radius: 6px;
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 12px;
  line-height: 1.6;
  max-height: 280px;
  overflow: auto;
  margin: 0;
  white-space: pre-wrap;
  word-break: break-all;
}

.vars-pane {
  padding: 0 0 12px;
}

.var-detail {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.var-sample {
  font-family: 'Cascadia Code', 'Fira Code', monospace;
  font-size: 12px;
  color: #606266;
  word-break: break-all;
}

.df-list {
  margin-top: 14px;
  padding: 0 4px;
}

.df-section-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 10px;
}

.df-card {
  margin-bottom: 14px;
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  padding: 10px;
  background: #fafbfc;
}

.df-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.df-footer {
  font-size: 12px;
  color: #909399;
  text-align: right;
  margin-top: 4px;
}

.charts-pane {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 0 0 12px;
}

.chart-card {
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  padding: 10px;
  background: #fafbfc;
}

.chart-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
  font-size: 14px;
  color: #303133;
}

.chart-img {
  width: 100%;
  max-height: 480px;
  object-fit: contain;
  display: block;
  border-radius: 4px;
  background: #fff;
}

@media (max-width: 768px) {
  .ws-toolbar {
    flex-direction: column;
    align-items: stretch;
  }
  .btn-text {
    display: none;
  }
}
</style>
