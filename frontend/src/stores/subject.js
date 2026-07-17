/** 学科状态管理 — 全局学科切换机制 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useSubjectStore = defineStore('subject', () => {
  // 当前选中的学科: 'agent' | 'datamining'
  const currentSubject = ref('agent')

  // 学科配置
  const subjects = ref([
    {
      key: 'agent',
      name: 'AI智能体',
      icon: '🤖',
      description: 'AI智能体学科学习平台',
      color: '#409EFF'
    },
    {
      key: 'datamining',
      name: '数据挖掘',
      icon: '📊',
      description: '数据挖掘学科学习平台',
      color: '#67C23A'
    }
  ])

  // 当前学科信息
  const currentSubjectInfo = computed(() => {
    return subjects.value.find(s => s.key === currentSubject.value) || subjects.value[0]
  })

  // 切换学科
  function switchSubject(subjectKey) {
    if (['agent', 'datamining'].includes(subjectKey)) {
      currentSubject.value = subjectKey
    }
  }

  // 获取当前学科名称
  const subjectName = computed(() => currentSubjectInfo.value?.name || 'AI智能体')

  // 判断是否为数据挖掘学科
  const isDataMining = computed(() => currentSubject.value === 'datamining')

  // 判断是否为智能体学科
  const isAgent = computed(() => currentSubject.value === 'agent')

  return {
    currentSubject,
    subjects,
    currentSubjectInfo,
    subjectName,
    isDataMining,
    isAgent,
    switchSubject
  }
}, {
  persist: {
    key: 'learning-platform-subject',
    storage: localStorage,
    paths: ['currentSubject']
  }
})
