import { ConfigProvider } from 'antd'
import zhCN from 'antd/locale/zh_CN'
import Chat from './pages/Chat'

export default function App() {
  return (
    <ConfigProvider locale={zhCN}>
      <Chat />
    </ConfigProvider>
  )
}
