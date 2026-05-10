import React, { useEffect, useState } from 'react'
import './index.css'

function App() {
  const [backendStatus, setBackendStatus] = useState('checking')
  const [statusMsg, setStatusMsg] = useState('正在连接后端...')

  useEffect(() => {
    fetch('/api/health')
      .then((res) => res.json())
      .then((data) => {
        setBackendStatus('connected')
        setStatusMsg(data.message || '后端服务正常运行')
      })
      .catch(() => {
        setBackendStatus('error')
        setStatusMsg('无法连接后端服务，请检查后端是否启动')
      })
  }, [])

  return (
    <div className="app-container">
      <h1 className="app-title">学科知识整合智能体系统</h1>
      <div className="status-bar">
        <div className={`status-dot ${backendStatus === 'connected' ? 'connected' : ''}`} />
        <span className="status-text">{statusMsg}</span>
      </div>
    </div>
  )
}

export default App
