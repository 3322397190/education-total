/**
 * statStore.js — 全局统计数据仓库（唯一数据源）
 *
 * 架构规则：
 * - 页面只读 state，不调 api
 * - refreshStatData() 一次性拉取 概览 + 掌握度 + 动态，全部完成后统一赋值
 * - 掌握度来自后端 get_user_knowledge_profile()，前端不写死任何数值
 */

import { defineStore } from 'pinia'
import { ref, computed, watch } from 'vue'
import {
  fetchStats,              // GET /api/analytics/stats
  fetchKnowledgeMastery,   // GET /api/diagnosis/profile
  fetchWeeklyReport,
  fetchMonthlyReport,
  fetchGrowthData,
  fetchRecentActivity,
  submitQuizResult,
  refreshStats as refreshApi,
} from '../api/statistics'

export const useStatStore = defineStore('statistics', () => {
  // ===== 概览卡片 =====
  const studyDays = ref(0)
  const totalQuestions = ref(0)
  const avgCorrectRate = ref(0)
  const quizCount = ref(0)
  const quizAvgScore = ref(0)
  const errorCount = ref(0)

  // ===== 图表 =====
  const weeklyStats = ref([])
  const knowledgeMastery = ref({})
  const masteryHasData = ref({})  // 哪些标签有真实数据（非默认值）

  // ===== 动态 =====
  const recentActivity = ref([])

  // ===== 报告 =====
  const weeklyReport = ref(null)
  const monthlyReport = ref(null)
  const growthData = ref(null)

  // ===== 状态 =====
  const loading = ref(false)

  // ===== 计算 =====
  const hasMasteryData = computed(() => Object.keys(knowledgeMastery.value).length > 0)

  // ===== 知识点 → 模块映射 =====
  // 将后端返回的细粒度知识点掌握度聚合为模块
  // 智能体学科模块
  const agentModuleNames = [
    '模块一：智能体基础通识',
    '模块二：大模型基座与提示词',
    '模块三：智能体核心能力',
    '模块四：智能体框架开发',
    '模块五：多智能体应用',
    '模块六：评估与安全前沿',
  ]

  const agentTagToModule = {
    'AI智能体定义': 0, '智能体核心特征': 0, '智能体分类': 0,
    '智能体与大模型区别': 0, '智能体应用边界': 0, '智能体架构设计': 0,
    'LLM上下文窗口': 1, 'Transformer架构': 1, '预训练与微调': 1,
    '模型参数能力': 1, '推理机制': 1, '模型局限性': 1,
    '零样本提示': 1, '角色提示': 1, '少样本提示': 1,
    '结构化输出提示': 1, '思维链Prompt': 1, 'Prompt优化技巧': 1,
    '任务拆解逻辑': 2, '推理链路算法': 2, '知识检索增强': 2,
    '自主决策算法': 2, '反思迭代机制': 2, '强化学习与智能体': 2,
    '框架基础': 3, 'Agent运行机制': 3, '记忆模块': 3,
    '行动-工具调用FunctionCalling': 3, '规划-任务分解': 3, '多模态智能体': 3,
    '场景落地实践': 4, '多Agent协作': 4, '分工机制': 4,
    '通信协议设计': 4, '冲突解决逻辑': 4, '多智能体系统架构': 4,
  }

  // 数据挖掘学科模块
  const dataminingModuleNames = [
    '数据挖掘基础',
    '数据预处理与特征工程',
    '关联分析与推荐',
    '分类与预测',
    '聚类分析与异常检测',
    '模型评估与综合应用',
  ]

  const dataminingTagToModule = {
    '数据挖掘基础': 0, 'KDD过程': 0, 'CRISP-DM': 0, '数据仓库': 0,
    '数据预处理': 1, '数据清洗': 1, '缺失值处理': 1, '特征工程': 1, '标准化': 1, '归一化': 1, '降维': 1, 'PCA': 1,
    '关联分析': 2, '关联规则': 2, 'Apriori': 2, 'FP-Growth': 2, '推荐系统': 2, '协同过滤': 2,
    '分类与预测': 3, '决策树': 3, '随机森林': 3, 'SVM': 3, '神经网络': 3, '深度学习': 3, '回归分析': 3,
    '聚类分析': 4, 'K-Means': 4, 'DBSCAN': 4, '层次聚类': 4, '异常检测': 4, '离群点检测': 4,
    '模型评估': 5, '交叉验证': 5, 'ROC': 5, 'AUC': 5, '过拟合': 5, '文本挖掘': 5, '综合项目': 5,
  }

  const moduleNames = computed(() => {
    try {
      const saved = localStorage.getItem('learning-platform-subject')
      if (saved) {
        const parsed = JSON.parse(saved)
        if (parsed.currentSubject === 'datamining') return dataminingModuleNames
      }
    } catch(e) {}
    return agentModuleNames
  })

  const tagToModule = computed(() => {
    try {
      const saved = localStorage.getItem('learning-platform-subject')
      if (saved) {
        const parsed = JSON.parse(saved)
        if (parsed.currentSubject === 'datamining') return dataminingTagToModule
      }
    } catch(e) {}
    return agentTagToModule
  })

  const moduleMastery = computed(() => {
    const raw = knowledgeMastery.value
    if (!raw || Object.keys(raw).length === 0) return {}

    const names = moduleNames.value
    const mapping = tagToModule.value

    // 按模块聚合
    const buckets = names.map(() => ({ sum: 0, count: 0 }))
    let totalDataPoints = 0

    for (const [tag, score] of Object.entries(raw)) {
      const modIdx = mapping[tag]
      if (modIdx === undefined) continue
      const num = Number(score)
      if (num == null || isNaN(num)) continue
      const hasData = masteryHasData.value[tag]
      if (hasData === true) { /* 有明确标记，允许 0 分 */ }
      else if (hasData === false) continue
      else if (num <= 0) continue
      buckets[modIdx].sum += num
      buckets[modIdx].count += 1
      totalDataPoints++
    }

    if (totalDataPoints === 0) return {}

    const result = {}
    names.forEach((name, i) => {
      if (buckets[i].count > 0) {
        result[name] = Math.round(buckets[i].sum / buckets[i].count * 100)
      } else {
        result[name] = 0
      }
    })

    return result
  })

  // ===== 调试：监听 knowledgeMastery 每次变化 =====
  watch(knowledgeMastery, (newVal, oldVal) => {
    console.log('[statStore watch] mastery 变化: 旧', Object.keys(oldVal || {}).length, '→ 新', Object.keys(newVal || {}).length)
  })

  // ================================================================
  //  内部加载函数
  // ================================================================

  async function loadOverview() {
    const stats = await fetchStats()
    studyDays.value       = stats.study_days || 0
    totalQuestions.value  = stats.total_questions || 0
    avgCorrectRate.value  = stats.avg_correct_rate || 0
    quizCount.value       = stats.quiz_count || 0
    quizAvgScore.value    = stats.quiz_avg_score || 0
    errorCount.value      = stats.error_count || 0
    weeklyStats.value     = stats.weekly_stats || []
  }

  async function loadKnowledgeMastery() {
    const data = await fetchKnowledgeMastery()
    console.log('[statStore] 后端原始 mastery:', JSON.stringify(data).slice(0, 200))
    knowledgeMastery.value = data.mastery || data
    masteryHasData.value = data.has_data || {}
    console.log('[statStore] Pinia mastery 已存入, 标签数:', Object.keys(knowledgeMastery.value).length)
  }

  async function loadRecentActivity() {
    try {
      recentActivity.value = await fetchRecentActivity()
    } catch (e) {
      console.warn('[statStore] 学习动态加载失败，保留现有数据:', e.message)
      // recentActivity 保持现有值（可能为空数组），不中断其他数据加载
    }
  }

  async function loadWeeklyReport() {
    try {
      loading.value = true
      weeklyReport.value = await fetchWeeklyReport()
    } catch (e) {
      console.warn('[statStore] 周报加载失败:', e.message)
    } finally {
      loading.value = false
    }
  }

  async function loadMonthlyReport() {
    try {
      loading.value = true
      monthlyReport.value = await fetchMonthlyReport()
    } catch (e) {
      console.warn('[statStore] 月报加载失败:', e.message)
    } finally {
      loading.value = false
    }
  }

  async function loadGrowthData() {
    try {
      loading.value = true
      growthData.value = await fetchGrowthData()
    } catch (e) {
      console.warn('[statStore] 成长数据加载失败:', e.message)
    } finally {
      loading.value = false
    }
  }

  // ================================================================
  //  对外公共方法
  // ================================================================

  /**
   * 【核心】做题提交后调用
   * 依次请求：① 提交结果记录  ② 概览统计  ③ 知识点掌握度  ④ 学习动态
   * 各接口独立容错，单个失败不影响其他数据更新
   */
  async function refreshStatData(result) {
    // 通知后端记录测评结果（跨设备同步到 learning_records 表）
    try {
      await submitQuizResult(result)
    } catch (e) {
      console.warn('[statStore.refreshStatData] 提交结果记录失败:', e.message)
    }

    // 各接口独立调用
    const settle = (p) => p.catch(e => {
      console.warn('[statStore.refreshStatData] 接口失败:', e.message)
      return null
    })

    const [statsResult, masteryResult, activityResult] = await Promise.all([
      settle(fetchStats()),
      settle(fetchKnowledgeMastery()),
      settle(fetchRecentActivity()),
    ])

    if (statsResult) {
      const s = statsResult
      studyDays.value       = s.study_days || 0
      totalQuestions.value  = s.total_questions || 0
      avgCorrectRate.value  = s.avg_correct_rate || 0
      quizCount.value       = s.quiz_count || 0
      quizAvgScore.value    = s.quiz_avg_score || 0
      errorCount.value      = s.error_count || 0
      weeklyStats.value     = s.weekly_stats || []
    }

    if (masteryResult) {
      knowledgeMastery.value = masteryResult.mastery || masteryResult
      masteryHasData.value = masteryResult.has_data || {}
    }

    if (activityResult) {
      recentActivity.value = activityResult
    }
  }

  /** 全量刷新（Dashboard 进入时调用，各接口独立容错） */
  async function refreshAll() {
    // 先验证后端可达
    try {
      await refreshApi()
    } catch (e) {
      console.warn('[statStore.refreshAll] 后端连通性检查失败:', e.message)
    }

    // 各接口独立调用，单个失败不影响其他数据
    const settle = (p) => p.catch(e => {
      console.warn('[statStore.refreshAll] 接口失败:', e.message)
      return null
    })

    const [statsResult, masteryResult, activityResult] = await Promise.all([
      settle(fetchStats()),
      settle(fetchKnowledgeMastery()),
      settle(fetchRecentActivity()),
    ])

    if (statsResult) {
      const s = statsResult
      studyDays.value       = s.study_days || 0
      totalQuestions.value  = s.total_questions || 0
      avgCorrectRate.value  = s.avg_correct_rate || 0
      quizCount.value       = s.quiz_count || 0
      quizAvgScore.value    = s.quiz_avg_score || 0
      errorCount.value      = s.error_count || 0
      weeklyStats.value     = s.weekly_stats || []
    }

    if (masteryResult) {
      knowledgeMastery.value = masteryResult.mastery || masteryResult
      masteryHasData.value = masteryResult.has_data || {}
    } else {
      console.warn('[statStore.refreshAll] 掌握度数据加载失败，保持现有数据')
    }

    if (activityResult) {
      recentActivity.value = activityResult
    } else {
      console.warn('[statStore.refreshAll] 学习动态加载失败，保持现有数据')
    }

    // 报告（异步，失败不影响主要数据）
    loadWeeklyReport().catch(() => {})
    loadMonthlyReport().catch(() => {})
    loadGrowthData().catch(() => {})
  }

  return {
    studyDays, totalQuestions, avgCorrectRate, quizCount, quizAvgScore, errorCount,
    weeklyStats, knowledgeMastery, masteryHasData, recentActivity,
    weeklyReport, monthlyReport, growthData, loading,
    hasMasteryData, moduleMastery, moduleNames, agentModuleNames, dataminingModuleNames,
    refreshStatData, refreshAll,
  }
})
