import { useState } from 'react'
import { Box } from '@mui/material'
import Sidebar from './components/Sidebar'
import Header from './components/Header'
import Dashboard from './components/Dashboard'
import ChatBot from './components/ChatBot'

function App() {
  const [sidebarOpen, setSidebarOpen] = useState(true)

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      <Sidebar open={sidebarOpen} />
      <Box
        sx={{
          flexGrow: 1,
          display: 'flex',
          flexDirection: 'column',
          ml: sidebarOpen ? '240px' : 0,
          transition: 'margin-left 0.3s ease',
        }}
      >
        <Header onMenuClick={() => setSidebarOpen(!sidebarOpen)} />
        <Dashboard />
      </Box>
      <ChatBot />
    </Box>
  )
}

export default App
