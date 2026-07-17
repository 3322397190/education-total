import axios from 'axios'
import { ElMessage } from 'element-plus'

// 基础地址：开发环境走 Vite 代理(/api)，生产环境从 .env.production 读取
const request = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 120000
})

request.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }

  // 自动注入当前学科参数
  try {
    const saved = localStorage.getItem('learning-platform-subject')
    if (saved) {
      const parsed = JSON.parse(saved)
      const subject = parsed.currentSubject || 'agent'
      // 对 GET 请求加 query 参数
      if (config.method === 'get' || config.method === 'GET') {
        if (!config.params) config.params = {}
        if (!config.params.subject) config.params.subject = subject
      }
      // 对 POST/PUT 请求，如果 body 是对象且没有 subject 字段，自动添加
      if ((config.method === 'post' || config.method === 'POST' ||
           config.method === 'put' || config.method === 'PUT') &&
          config.data && typeof config.data === 'object' && !(config.data instanceof FormData)) {
        if (!('subject' in config.data)) {
          config.data.subject = subject
        }
      }
      // 同时在 header 中也携带（作为备用）
      config.headers['X-Subject'] = subject
    }
  } catch (e) {
    // ignore parse errors
  }

  // 开发调试：打印实际请求 URL
  if (import.meta.env.DEV) {
    console.log('[API]', config.method?.toUpperCase(), config.baseURL + config.url)
  }
  return config
})

request.interceptors.response.use(
  response => {
    const data = response.data
    if (data.code !== 200) {
      ElMessage.error(data.message || '请求失败')
      return Promise.reject(new Error(data.message))
    }
    return data.data
  },
  error => {
    // 401 → 清除过期 token，跳转登录
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      if (window.location.pathname !== '/login') {
        window.location.href = '/login'
      }
    }
    const errorMsg = error.response?.data?.detail
      || error.response?.data?.message
      || error.message
      || '网络错误，请稍后重试'
    console.error('[API Error]', error.config?.url, errorMsg)
    ElMessage.error(errorMsg)
    return Promise.reject(error)
  }
)

export default request
