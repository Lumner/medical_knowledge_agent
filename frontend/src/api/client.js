import axios from 'axios'

const client = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: { 'Content-Type': 'application/json' },
})

// 请求拦截器：自动附加 session_id
client.interceptors.request.use((config) => {
  const sessionId = localStorage.getItem('session_id') || 'default'
  config.params = { ...config.params, session_id: sessionId }
  return config
})

export default client
