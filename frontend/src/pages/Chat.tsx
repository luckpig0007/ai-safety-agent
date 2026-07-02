import { useState } from 'react'
import { Input, Button, Card, Space } from 'antd'
import MessageBubble from '../components/MessageBubble'

const { TextArea } = Input

type Msg = { role: 'user' | 'ai'; content: string }

/**
 * 对话窗口空壳。POST /api/v1/chat（SSE 流式），逐字渲染 AI 回复。
 * 骨架只验证前后端链路；识隐患/问数/问文档的卡片渲染待 Codex 按 TASKS Task 6/10/11 实现。
 */
export default function Chat() {
  const [messages, setMessages] = useState<Msg[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  async function send() {
    if (!input.trim() || loading) return
    const text = input
    setInput('')
    setMessages(m => [...m, { role: 'user', content: text }])
    setLoading(true)

    let aiText = ''
    const pushAi = () => setMessages(m => {
      const next = [...m]
      const last = next[next.length - 1]
      if (last && last.role === 'ai') next[next.length - 1] = { role: 'ai', content: aiText }
      else next.push({ role: 'ai', content: aiText })
      return next
    })

    try {
      const res = await fetch('/api/v1/chat', {
        method: 'POST',
        headers: { Authorization: 'Bearer stub-key', 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: text }),
      })
      const reader = res.body?.getReader()
      const decoder = new TextDecoder()
      let buf = ''
      if (reader) {
        while (true) {
          const { done, value } = await reader.read()
          if (done) break
          buf += decoder.decode(value, { stream: true })
          const lines = buf.split('\n')
          buf = lines.pop() || ''
          for (const line of lines) {
            if (!line.startsWith('data:')) continue
            try {
              const payload = JSON.parse(line.slice(5).trim())
              if (payload.type === 'text') {
                aiText += payload.content
                pushAi()
              }
            } catch {
              /* 非 JSON（如 keepalive），忽略 */
            }
          }
        }
      }
      if (!aiText) setMessages(m => [...m, { role: 'ai', content: '（无响应）' }])
    } catch {
      setMessages(m => [...m, { role: 'ai', content: '网络异常，请稍后再试' }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <Card title="AI小浩（骨架）" style={{ maxWidth: 720, margin: '24px auto' }}>
      <div style={{ minHeight: 320, padding: 12, background: '#fafafa', borderRadius: 8 }}>
        {messages.length === 0 && (
          <div style={{ color: '#999' }}>输入消息开始对话（识隐患/问数/问文档功能待 Codex 按 TASKS 实现）</div>
        )}
        <Space direction="vertical" style={{ width: '100%' }}>
          {messages.map((m, i) => (
            <MessageBubble key={i} role={m.role} content={m.content} />
          ))}
          {loading && <div style={{ color: '#999' }}>正在思考...</div>}
        </Space>
      </div>
      <Space.Compact style={{ width: '100%', marginTop: 12 }}>
        <TextArea
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="输入消息，回车发送（Shift+回车换行）"
          autoSize={{ minRows: 1, maxRows: 4 }}
          onPressEnter={e => {
            if (!e.shiftKey) {
              e.preventDefault()
              send()
            }
          }}
        />
        <Button type="primary" onClick={send} loading={loading}>发送</Button>
      </Space.Compact>
    </Card>
  )
}
