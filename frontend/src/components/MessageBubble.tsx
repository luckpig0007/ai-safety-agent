import { Tag } from 'antd'

/** 消息气泡：用户右对齐蓝底，AI 左对齐白底带"小浩"标签。对应 PRD 6.x 卡片渲染的前置组件。 */
export default function MessageBubble({ role, content }: { role: 'user' | 'ai'; content: string }) {
  const isUser = role === 'user'
  return (
    <div style={{ display: 'flex', justifyContent: isUser ? 'flex-end' : 'flex-start' }}>
      <div
        style={{
          maxWidth: '80%',
          padding: '8px 12px',
          borderRadius: 8,
          background: isUser ? '#1677ff' : '#fff',
          color: isUser ? '#fff' : '#333',
          border: isUser ? 'none' : '1px solid #e8e8e8',
          whiteSpace: 'pre-wrap',
        }}
      >
        {!isUser && <Tag color="blue" style={{ marginBottom: 4 }}>小浩</Tag>}
        <div>{content}</div>
      </div>
    </div>
  )
}
