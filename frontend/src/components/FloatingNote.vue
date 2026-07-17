<template>
  <!-- 悬浮便签 - 收起态（圆形按钮，可拖拽） -->
  <div
    v-if="state === 'collapsed'"
    ref="collapsedRef"
    class="floating-note-collapsed"
    :class="{ 'is-inactive': !isHoveringCollapsed, 'is-dragging': isDragging }"
    :style="collapsedStyle"
    @mouseenter="isHoveringCollapsed = true"
    @mouseleave="isHoveringCollapsed = false"
    @mousedown="onFloatDragStart"
    @dblclick="state = 'expanded'"
    title="拖拽移动 | 双击打开便签"
  >
    <el-icon :size="22"><Notebook /></el-icon>
    <span v-if="notes.length" class="collapsed-badge">{{ notes.length }}</span>
  </div>

  <!-- 悬浮便签 - 展开态（左侧边栏 + 右侧内容，整体可拖拽） -->
  <div
    v-else-if="state === 'expanded'"
    ref="expandedRef"
    class="floating-note-expanded"
    :class="{ 'is-inactive': !isHoveringExpanded, 'is-sidebar-collapsed': !isSidebarOpen }"
    :style="windowStyle"
    @mouseenter="isHoveringExpanded = true"
    @mouseleave="isHoveringExpanded = false"
  >
    <!-- 左侧边栏 -->
    <aside class="note-sidebar" :class="{ 'is-collapsed': !isSidebarOpen }">
      <!-- 边栏顶部标题区（可拖拽） -->
      <div class="sidebar-header" @mousedown="onDragStart">
        <div class="sidebar-title">
          <el-icon :size="16"><Notebook /></el-icon>
          <span v-if="isSidebarOpen" class="sidebar-title-text">便签 ({{ notes.length }})</span>
        </div>
        <div class="sidebar-header-actions">
          <div
            class="sidebar-toggle"
            :title="isSidebarOpen ? '收起边栏' : '展开边栏'"
            @click.stop="toggleSidebar"
          >
            <el-icon :size="14"><Fold v-if="isSidebarOpen" /><Expand v-else /></el-icon>
          </div>
          <el-button
            v-if="isSidebarOpen"
            link
            :icon="Minus"
            class="sidebar-action-btn"
            title="最小化"
            @click.stop="state = 'minimized'"
          />
          <el-button
            v-if="isSidebarOpen"
            link
            :icon="Close"
            class="sidebar-action-btn sidebar-close-btn"
            title="关闭"
            @click.stop="state = 'collapsed'"
          />
        </div>
      </div>

      <!-- 边栏操作按钮 -->
      <div v-if="isSidebarOpen" class="sidebar-actions">
        <el-button link :icon="Plus" class="sidebar-action-btn" title="新建便签" @click.stop="addNote" />
        <el-button link :icon="CopyDocument" class="sidebar-action-btn" title="复制当前便签内容" @click.stop="copyCurrent" />
        <el-button link :icon="Delete" class="sidebar-action-btn" title="删除当前便签" @click.stop="deleteCurrent" />
      </div>

      <!-- 笔记列表 -->
      <div v-if="isSidebarOpen" class="sidebar-list">
        <div
          v-for="note in notes"
          :key="note.id"
          class="sidebar-item"
          :class="{ 'is-active': note.id === currentNoteId }"
          @click="switchNote(note.id)"
        >
          <el-icon :size="14" class="sidebar-item-icon"><Notebook /></el-icon>
          <span class="sidebar-item-title" :title="note.title || '未命名'">{{ note.title || '未命名' }}</span>
        </div>
      </div>

    </aside>

    <!-- 右侧主内容区 -->
    <div class="note-main">
      <!-- 当前笔记标题编辑行 -->
      <div class="note-title-row">
        <input
          v-model="currentNoteTitle"
          class="note-title-input"
          placeholder="便签标题（点击可编辑）"
          @input="onTitleChange"
          @blur="onTitleBlur"
          maxlength="50"
        />
      </div>

      <!-- 正文编辑区 -->
      <div class="note-body">
        <textarea
          ref="textareaRef"
          v-model="currentNoteContent"
          class="note-textarea"
          placeholder="在这里记录灵感、笔记或待办事项…"
          @input="onContentChange"
        />
      </div>

      <!-- 底部状态栏 -->
      <div class="note-footer">
        <span class="note-footer-char-count">{{ (currentNoteContent || '').length }} 字</span>
        <span class="note-footer-time" v-if="currentNoteUpdatedAt">
          {{ formatTime(currentNoteUpdatedAt) }}
        </span>
      </div>
    </div>
  </div>

  <!-- 悬浮便签 - 最小化态（胶囊条，可拖拽） -->
  <div
    v-else-if="state === 'minimized'"
    class="floating-note-minimized"
    :class="{ 'is-inactive': !isHoveringMinimized, 'is-dragging': isDragging }"
    :style="collapsedStyle"
    @mouseenter="isHoveringMinimized = true"
    @mouseleave="isHoveringMinimized = false"
    @mousedown="onFloatDragStart"
    @dblclick="state = 'expanded'"
    title="拖拽移动 | 双击还原便签"
  >
    <el-icon :size="16"><Notebook /></el-icon>
    <span class="minimized-label">便签</span>
    <span class="minimized-count" v-if="notes.length > 1">{{ notes.length }}</span>
    <span class="minimized-preview" v-if="currentNoteTitle">{{ currentNoteTitle }}</span>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted, nextTick } from 'vue'
import { Notebook, CopyDocument, Delete, Minus, Close, Plus, Fold, Expand } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

// ===== 生成唯一 ID =====
function uuid() {
  return Date.now().toString(36) + Math.random().toString(36).slice(2, 8)
}

// ===== 笔记数据模型 =====
const NOTES_KEY = 'floating_note_notes'
const POSITION_KEY = 'floating_note_position'
const ACTIVE_KEY = 'floating_note_active_id'
const SIDEBAR_OPEN_KEY = 'floating_note_sidebar_open'

const notes = ref([])
const currentNoteId = ref('')

const currentNoteTitle = ref('')
const currentNoteContent = ref('')
const currentNoteUpdatedAt = ref(null)

const currentNote = computed(() => notes.value.find(n => n.id === currentNoteId.value))

// ===== 状态 =====
const state = ref('collapsed')
const isHoveringCollapsed = ref(false)
const isHoveringExpanded = ref(false)
const isHoveringMinimized = ref(false)
const isSidebarOpen = ref(true)

// 窗口位置
const windowX = ref(-1)
const windowY = ref(-1)
const floatX = ref(-1)
const floatY = ref(-1)
const windowWidth = ref(420)
const windowHeight = ref(440)

const floatSize = computed(() => state.value === 'minimized' ? 40 : 52)

// 拖拽
const isDragging = ref(false)
const dragMode = ref('')
const dragStartMouseX = ref(0)
const dragStartMouseY = ref(0)
const dragStartWindowX = ref(0)
const dragStartWindowY = ref(0)
const dragStartFloatX = ref(0)
const dragStartFloatY = ref(0)

const textareaRef = ref(null)
const expandedRef = ref(null)

// ===== 样式计算 =====
const collapsedStyle = computed(() => {
  if (floatX.value < 0 || floatY.value < 0) return {}
  return { left: floatX.value + 'px', top: floatY.value + 'px', right: 'auto', bottom: 'auto' }
})

const windowStyle = computed(() => {
  if (windowX.value < 0 || windowY.value < 0) {
    return { width: windowWidth.value + 'px', height: windowHeight.value + 'px' }
  }
  return {
    width: windowWidth.value + 'px',
    height: windowHeight.value + 'px',
    left: windowX.value + 'px',
    top: windowY.value + 'px',
    right: 'auto',
    bottom: 'auto',
  }
})

// ===== 存储 =====
function loadNotes() {
  try {
    const raw = localStorage.getItem(NOTES_KEY)
    if (raw) notes.value = JSON.parse(raw)
  } catch {}
}

function saveNotes() {
  try {
    localStorage.setItem(NOTES_KEY, JSON.stringify(notes.value))
  } catch {}
}

function loadActiveId() {
  try {
    const id = localStorage.getItem(ACTIVE_KEY)
    if (id && notes.value.some(n => n.id === id)) {
      currentNoteId.value = id
      return
    }
  } catch {}
  if (notes.value.length > 0) currentNoteId.value = notes.value[0].id
}

function saveActiveId() {
  try {
    localStorage.setItem(ACTIVE_KEY, currentNoteId.value || '')
  } catch {}
}

function loadSidebarState() {
  try {
    const saved = localStorage.getItem(SIDEBAR_OPEN_KEY)
    if (saved !== null) isSidebarOpen.value = saved === 'true'
  } catch {}
}

function saveSidebarState() {
  try {
    localStorage.setItem(SIDEBAR_OPEN_KEY, String(isSidebarOpen.value))
  } catch {}
}

function toggleSidebar() {
  isSidebarOpen.value = !isSidebarOpen.value
  saveSidebarState()
}

function syncCurrentToNotes() {
  const note = notes.value.find(n => n.id === currentNoteId.value)
  if (!note) return
  note.title = currentNoteTitle.value
  note.content = currentNoteContent.value
  note.updatedAt = Date.now()
  currentNoteUpdatedAt.value = note.updatedAt
  saveNotes()
}

function syncToEditor() {
  const note = currentNote.value
  if (note) {
    currentNoteTitle.value = note.title || ''
    currentNoteContent.value = note.content || ''
    currentNoteUpdatedAt.value = note.updatedAt
  } else {
    currentNoteTitle.value = ''
    currentNoteContent.value = ''
    currentNoteUpdatedAt.value = null
  }
}

function debounce(fn, ms = 500) {
  let timer
  return (...args) => {
    clearTimeout(timer)
    timer = setTimeout(() => fn(...args), ms)
  }
}

const onContentChange = debounce(() => syncCurrentToNotes(), 500)

function onTitleChange() { syncCurrentToNotes() }
function onTitleBlur() { syncCurrentToNotes() }

function migrateOldData() {
  const oldKey = 'floating_note_content'
  try {
    const oldContent = localStorage.getItem(oldKey)
    if (oldContent !== null) {
      const note = {
        id: uuid(),
        title: '我的第一条笔记',
        content: oldContent,
        createdAt: Date.now(),
        updatedAt: Date.now(),
      }
      notes.value = [note]
      currentNoteId.value = note.id
      saveNotes()
      localStorage.removeItem(oldKey)
      saveActiveId()
    }
  } catch {}
}

// ===== 笔记操作 =====
function switchNote(id) {
  syncCurrentToNotes()
  currentNoteId.value = id
  syncToEditor()
  saveActiveId()
}

function addNote() {
  syncCurrentToNotes()
  const note = {
    id: uuid(),
    title: '',
    content: '',
    createdAt: Date.now(),
    updatedAt: Date.now(),
  }
  notes.value.push(note)
  currentNoteId.value = note.id
  syncToEditor()
  saveNotes()
  saveActiveId()
  nextTick(() => {
    const el = document.querySelector('.note-title-input')
    el?.focus()
  })
}

async function deleteCurrent() {
  const note = currentNote.value
  if (!note) return
  const hasContent = note.content.trim().length > 0 || note.title.trim().length > 0
  if (hasContent) {
    try {
      await ElMessageBox.confirm(
        `确定删除"${note.title || '未命名'}"吗？内容将无法恢复。`,
        '删除便签',
        { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }
      )
    } catch { return }
  }
  notes.value = notes.value.filter(n => n.id !== note.id)
  saveNotes()
  if (notes.value.length === 0) {
    currentNoteId.value = ''
    currentNoteTitle.value = ''
    currentNoteContent.value = ''
    currentNoteUpdatedAt.value = null
  } else {
    currentNoteId.value = notes.value[0].id
    syncToEditor()
  }
  saveActiveId()
  ElMessage.success('便签已删除')
}

function copyCurrent() {
  const text = currentNoteContent.value || ''
  if (!text.trim()) {
    ElMessage.warning('当前便签内容为空')
    return
  }
  navigator.clipboard.writeText(text).then(() => {
    ElMessage.success('已复制到剪贴板')
  }).catch(() => {
    const ta = document.createElement('textarea')
    ta.value = text
    ta.style.position = 'fixed'
    ta.style.left = '-9999px'
    document.body.appendChild(ta)
    ta.select()
    document.execCommand('copy')
    document.body.removeChild(ta)
    ElMessage.success('已复制到剪贴板')
  })
}

function formatTime(ts) {
  return new Date(ts).toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

// ===== 拖拽逻辑 =====
function clampPosition(x, y) {
  const viewW = window.innerWidth
  const viewH = window.innerHeight
  const w = windowWidth.value
  const h = windowHeight.value
  const snap = 20
  if (x < snap) x = 0
  if (x < 0) x = 0
  const r = x + w
  if (r > viewW - snap) x = viewW - w
  if (r > viewW) x = viewW - w
  if (y < snap) y = 0
  if (y < 0) y = 0
  const b = y + h
  if (b > viewH - snap) y = viewH - h
  if (b > viewH) y = viewH - h
  return { x, y }
}

function clampFloatPosition(x, y) {
  const viewW = window.innerWidth
  const viewH = window.innerHeight
  const size = floatSize.value
  const snap = 20
  if (x < snap) x = 0
  if (x < 0) x = 0
  if (x + size > viewW - snap) x = viewW - size
  if (x + size > viewW) x = viewW - size
  if (y < snap) y = 0
  if (y < 0) y = 0
  if (y + size > viewH - snap) y = viewH - size
  if (y + size > viewH) y = viewH - size
  return { x, y }
}

function onFloatDragStart(event) {
  if (event.button !== 0) return
  isDragging.value = true
  dragMode.value = 'float'
  dragStartMouseX.value = event.clientX
  dragStartMouseY.value = event.clientY
  if (floatX.value < 0) {
    const el = event.currentTarget.getBoundingClientRect()
    floatX.value = el.left
    floatY.value = el.top
  }
  dragStartFloatX.value = floatX.value
  dragStartFloatY.value = floatY.value
  event.preventDefault()
  event.stopPropagation()
}

function onDragStart(event) {
  if (event.button !== 0) return
  isDragging.value = true
  dragMode.value = 'window'
  dragStartMouseX.value = event.clientX
  dragStartMouseY.value = event.clientY
  if (windowX.value < 0) {
    const rect = expandedRef.value?.getBoundingClientRect()
    if (rect) {
      windowX.value = rect.left
      windowY.value = rect.top
    } else {
      windowX.value = window.innerWidth - windowWidth.value - 24
      windowY.value = window.innerHeight - windowHeight.value - 24
    }
  }
  dragStartWindowX.value = windowX.value
  dragStartWindowY.value = windowY.value
  event.preventDefault()
}

function onDragMove(event) {
  if (!isDragging.value) return
  if (dragMode.value === 'float') {
    const dx = event.clientX - dragStartMouseX.value
    const dy = event.clientY - dragStartMouseY.value
    const c = clampFloatPosition(dragStartFloatX.value + dx, dragStartFloatY.value + dy)
    floatX.value = c.x
    floatY.value = c.y
  } else {
    const dx = event.clientX - dragStartMouseX.value
    const dy = event.clientY - dragStartMouseY.value
    const c = clampPosition(dragStartWindowX.value + dx, dragStartWindowY.value + dy)
    windowX.value = c.x
    windowY.value = c.y
  }
}

function onDragEnd() {
  if (!isDragging.value) return
  isDragging.value = false
  dragMode.value = ''
  savePosition()
}

function loadPosition() {
  try {
    const saved = localStorage.getItem(POSITION_KEY)
    if (saved) {
      const pos = JSON.parse(saved)
      if (pos.winX !== undefined) { windowX.value = pos.winX; windowY.value = pos.winY }
      if (pos.fltX !== undefined) { floatX.value = pos.fltX; floatY.value = pos.fltY }
    }
  } catch {}
}

function savePosition() {
  try {
    localStorage.setItem(POSITION_KEY, JSON.stringify({
      winX: windowX.value, winY: windowY.value,
      fltX: floatX.value, fltY: floatY.value,
    }))
  } catch {}
}

watch(currentNoteId, () => syncToEditor())

onMounted(() => {
  migrateOldData()
  loadNotes()
  loadActiveId()
  syncToEditor()
  loadPosition()
  loadSidebarState()
  document.addEventListener('mousemove', onDragMove)
  document.addEventListener('mouseup', onDragEnd)
})

onUnmounted(() => {
  syncCurrentToNotes()
  document.removeEventListener('mousemove', onDragMove)
  document.removeEventListener('mouseup', onDragEnd)
})
</script>

<style scoped>
/* ===== 收起态 - 圆形按钮 ===== */
.floating-note-collapsed {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 9999;
  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
  box-shadow: 0 4px 16px rgba(253, 160, 133, 0.35);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: grab;
  color: #fff;
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1),
              opacity 0.3s,
              box-shadow 0.3s;
  user-select: none;
}
.floating-note-collapsed:active { cursor: grabbing; }
.floating-note-collapsed.is-dragging { transition: none; transform: none !important; opacity: 1; }
.floating-note-collapsed.is-inactive { opacity: 0.85; }
.floating-note-collapsed:hover { transform: scale(1.1); box-shadow: 0 8px 28px rgba(253, 160, 133, 0.5); opacity: 1; }
.floating-note-collapsed:active { transform: scale(0.95); }

.collapsed-badge {
  position: absolute;
  top: -4px;
  right: -4px;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #e74c3c;
  color: #fff;
  font-size: 11px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 6px rgba(231, 76, 60, 0.4);
  line-height: 1;
}

/* ===== 展开态 - 矩形记事本窗口 ===== */
.floating-note-expanded {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 9999;
  display: flex;
  flex-direction: row;
  background: #fffef7;
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.12), 0 2px 8px rgba(0, 0, 0, 0.06);
  overflow: hidden;
  transition: opacity 0.3s, box-shadow 0.3s, width 0.25s cubic-bezier(0.34, 0.69, 0.1, 1);
  border: 1px solid rgba(0, 0, 0, 0.06);
}
.floating-note-expanded.is-inactive { opacity: 0.88; }
.floating-note-expanded:hover { box-shadow: 0 12px 40px rgba(0, 0, 0, 0.18), 0 4px 12px rgba(0, 0, 0, 0.08); opacity: 1; }

/* 左侧边栏 */
.note-sidebar {
  width: 170px;
  flex-shrink: 0;
  display: flex;
  flex-direction: column;
  background: linear-gradient(180deg, #f6d365 0%, #fda085 100%);
  color: #fff;
  transition: width 0.25s cubic-bezier(0.34, 0.69, 0.1, 1);
  overflow: hidden;
  position: relative;
}
.note-sidebar.is-collapsed { width: 36px; }

/* 边栏顶部标题区（可拖拽） */
.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 40px;
  padding: 0 4px 0 10px;
  cursor: grab;
  user-select: none;
  flex-shrink: 0;
}
.sidebar-header:active { cursor: grabbing; }
.sidebar-title {
  display: flex;
  align-items: center;
  gap: 6px;
  overflow: hidden;
}
.sidebar-title-text {
  font-size: 14px;
  font-weight: 600;
  white-space: nowrap;
}

.sidebar-header-actions {
  display: flex;
  align-items: center;
  gap: 1px;
}

/* 收拉键 */
.sidebar-toggle {
  width: 22px;
  height: 22px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: #fff;
  transition: background 0.15s, transform 0.2s;
  flex-shrink: 0;
}
.sidebar-toggle:hover { background: rgba(255, 255, 255, 0.2); transform: scale(1.1); }

/* 边栏操作按钮 */
.sidebar-actions {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  padding: 4px 6px 8px;
  flex-shrink: 0;
}
.sidebar-action-btn {
  color: rgba(255, 255, 255, 0.9) !important;
  padding: 4px !important;
  border-radius: 6px !important;
  transition: background 0.15s, color 0.15s;
}
.sidebar-action-btn:hover { color: #fff !important; background: rgba(255, 255, 255, 0.2) !important; }
.sidebar-close-btn:hover { background: rgba(220, 53, 69, 0.6) !important; }

/* 笔记列表 */
.sidebar-list {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 4px 6px;
  scrollbar-width: thin;
  scrollbar-color: rgba(255, 255, 255, 0.3) transparent;
}
.sidebar-list::-webkit-scrollbar { width: 4px; }
.sidebar-list::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.3); border-radius: 2px; }
.sidebar-item {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 8px 10px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 13px;
  color: rgba(255, 255, 255, 0.9);
  transition: background 0.15s, color 0.15s;
  user-select: none;
  margin-bottom: 2px;
}
.sidebar-item:hover { background: rgba(255, 255, 255, 0.15); color: #fff; }
.sidebar-item.is-active {
  background: rgba(255, 255, 255, 0.9);
  color: #fda085;
  font-weight: 600;
}
.sidebar-item-icon { flex-shrink: 0; }
.sidebar-item-title {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* 右侧主内容区 */
.note-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
  background: #fffef7;
}

/* 标题编辑行 */
.note-title-row {
  flex-shrink: 0;
  padding: 6px 12px 4px;
  border-bottom: 1px dashed rgba(0, 0, 0, 0.05);
}
.note-title-input {
  width: 100%;
  border: none;
  outline: none;
  background: transparent;
  font-size: 14px;
  font-weight: 600;
  color: #444;
  line-height: 1.5;
  font-family: 'Microsoft YaHei', 'PingFang SC', -apple-system, sans-serif;
}
.note-title-input::placeholder { color: #c0c0c0; font-weight: 400; font-style: italic; }

/* 正文区 */
.note-body {
  flex: 1;
  overflow: hidden;
  padding: 8px 12px 12px;
}
.note-textarea {
  width: 100%;
  height: 100%;
  border: none;
  outline: none;
  resize: none;
  background: transparent;
  font-size: 14px;
  line-height: 1.75;
  color: #333;
  font-family: 'Microsoft YaHei', 'PingFang SC', -apple-system, sans-serif;
}
.note-textarea::placeholder { color: #b0b0b0; font-style: italic; }

/* 底部状态栏 */
.note-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 28px;
  padding: 0 12px;
  font-size: 11px;
  color: #aaa;
  border-top: 1px solid rgba(0, 0, 0, 0.05);
  flex-shrink: 0;
  background: rgba(0, 0, 0, 0.01);
}
.note-footer-time { color: #ccc; }

/* ===== 最小化态 - 胶囊条 ===== */
.floating-note-minimized {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 9999;
  display: flex;
  align-items: center;
  gap: 8px;
  height: 40px;
  padding: 0 16px;
  border-radius: 20px;
  background: linear-gradient(135deg, #f6d365 0%, #fda085 100%);
  box-shadow: 0 4px 16px rgba(253, 160, 133, 0.35);
  cursor: grab;
  color: #fff;
  font-size: 13px;
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1),
              opacity 0.3s,
              box-shadow 0.3s;
  user-select: none;
  white-space: nowrap;
}
.floating-note-minimized:active { cursor: grabbing; }
.floating-note-minimized.is-dragging { transition: none; transform: none !important; opacity: 1; }
.floating-note-minimized.is-inactive { opacity: 0.85; }
.floating-note-minimized:hover { transform: scale(1.05); box-shadow: 0 8px 28px rgba(253, 160, 133, 0.5); opacity: 1; }
.minimized-label { font-weight: 600; letter-spacing: 0.5px; }
.minimized-count {
  width: 18px; height: 18px; border-radius: 50%;
  background: rgba(255, 255, 255, 0.3);
  font-size: 11px; font-weight: 700;
  display: flex; align-items: center; justify-content: center; line-height: 1;
}
.minimized-preview {
  color: rgba(255, 255, 255, 0.75);
  font-size: 12px;
  max-width: 100px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* ===== 响应式 ===== */
@media (max-width: 520px) {
  .floating-note-expanded {
    width: 340px !important; height: 400px !important;
    right: 8px !important; bottom: 8px !important;
    left: auto !important; top: auto !important;
  }
  .note-sidebar { width: 130px !important; }
  .note-sidebar.is-collapsed { width: 32px !important; }
  .floating-note-collapsed { right: 12px; bottom: 12px; }
  .floating-note-minimized { right: 12px; bottom: 12px; }
}
</style>
