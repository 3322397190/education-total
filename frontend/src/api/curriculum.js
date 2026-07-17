// 课程内容 API 客户端
import request from './request'

export const listModules = () => request.get('/curriculum/modules')
export const getModule = (id) => request.get(`/curriculum/modules/${id}`)
export const getLesson = (id) => request.get(`/curriculum/lessons/${id}`)
export const listGlossary = (params) => request.get('/curriculum/glossary', { params })
export const getStats = () => request.get('/curriculum/stats')

export const listQuestions = (params) => request.get('/quiz/questions', { params })
export const getQuestion = (id, reveal = false) => request.get(`/quiz/questions/${id}`, { params: { reveal } })
export const checkAnswers = (data) => request.post('/quiz/check', data)
export const listGenerators = () => request.get('/quiz/generator/list')
export const runGenerator = (name, params) => request.get(`/quiz/generator/${name}`, { params })

export const listExperiments = (params) => request.get('/experiments', { params })
export const getExperiment = (id) => request.get(`/experiments/${id}`)
export const submitExperiment = (id, data) => request.post(`/experiments/${id}/submit`, data)

export const listProjects = () => request.get('/projects')
export const getProject = (id) => request.get(`/projects/${id}`)

export const listPapers = () => request.get('/papers')
export const getPaper = (id) => request.get(`/papers/${id}`)

export const rebuildRag = () => request.post('/rag/index/rebuild', {})
export const askRag = (data) => request.post('/rag/ask', data)
