import request from './request'

// 课程目录
export const listCodingLessons = (category) => request.get('/coding/lessons', { params: { category } })

// 课程详情
export const getCodingLesson = (lessonId) => request.get(`/coding/lessons/${lessonId}`)

// 单步参考答案/提示
export const getStepAnswer = (lessonId, stepId) => request.get(`/coding/lessons/${lessonId}/step/${stepId}/answer`)

// 最终挑战
export const getLessonChallenge = (lessonId) => request.get(`/coding/lessons/${lessonId}/challenge`)

// 运行 + 评测
export const runCodingStep = (data) => request.post('/coding/run', data)

// 仅运行不评测
export const checkRuntime = (data) => request.post('/coding/check-runtime', data)

// 进度
export const getCodingProgress = (lessonId) => request.get(`/coding/progress/${lessonId}`)
export const updateCodingProgress = (lessonId, data) => request.put(`/coding/progress/${lessonId}`, data)
export const resetCodingProgress = (lessonId) => request.delete(`/coding/progress/${lessonId}`)

// 学习总结
export const saveCodingSummary = (lessonId, summary) => request.post(`/coding/summary/${lessonId}`, summary)
export const listCodingSummaries = (lessonId) => request.get('/coding/summaries', { params: { lesson_id: lessonId } })

// 错题
export const listCodingErrors = (lessonId) => request.get('/coding/errors', { params: { lesson_id: lessonId } })
