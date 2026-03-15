import { useState, useRef, useEffect } from 'react'
import {
    Fab, Box, Paper, Typography, TextField, IconButton,
    Slide, Avatar, Chip, CircularProgress,
    InputAdornment,
} from '@mui/material'
import {
    SmartToy, Send, Close,
} from '@mui/icons-material'
import axios from 'axios'

const API_BASE = 'http://localhost:8000'

// Simulated logged-in student
const LOGGED_IN_STUDENT = 'Aarav Sharma'

export default function ChatBot() {
    const [open, setOpen] = useState(false)
    const [messages, setMessages] = useState([{
        role: 'assistant',
        content: `Hey ${LOGGED_IN_STUDENT.split(' ')[0]}! 👋 I'm your KLU Campus Assistant. Ask me anything about your academics, CP stats, fests, or club activities!`,
    }])
    const [input, setInput] = useState('')
    const [loading, setLoading] = useState(false)
    const [sessionId] = useState(`session_${LOGGED_IN_STUDENT.toLowerCase().replace(/\s+/g, '_')}`)
    const [registered, setRegistered] = useState(false)
    const messagesEndRef = useRef(null)

    // Auto-register the logged-in student when the chat is first opened
    useEffect(() => {
        if (open && !registered) {
            axios.post(`${API_BASE}/register`, {
                session_id: sessionId,
                student_name: LOGGED_IN_STUDENT,
            })
                .then(() => setRegistered(true))
                .catch(() => {
                    // Registration failed — chat will still work, just without personalization
                    setRegistered(true)
                })
        }
    }, [open])

    // Scroll to bottom on new messages
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    }, [messages])

    const handleSend = async () => {
        if (!input.trim() || loading) return

        const userMsg = input.trim()
        setInput('')
        setMessages(prev => [...prev, { role: 'user', content: userMsg }])
        setLoading(true)

        try {
            const res = await axios.post(`${API_BASE}/chat`, {
                query: userMsg,
                session_id: sessionId,
                student_name: LOGGED_IN_STUDENT,
            })
            setMessages(prev => [...prev, {
                role: 'assistant',
                content: res.data.answer,
                collection: res.data.collection,
            }])
        } catch (err) {
            setMessages(prev => [...prev, {
                role: 'assistant',
                content: 'Sorry, something went wrong. Please make sure the backend is running on port 8000.',
            }])
        } finally {
            setLoading(false)
        }
    }

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault()
            handleSend()
        }
    }

    // Floating circle button
    if (!open) {
        return (
            <Fab
                onClick={() => setOpen(true)}
                sx={{
                    position: 'fixed',
                    bottom: 28,
                    right: 28,
                    width: 60,
                    height: 60,
                    background: 'linear-gradient(135deg, #e67e22, #f39c12)',
                    boxShadow: '0 4px 20px rgba(230, 126, 34, 0.4)',
                    transition: 'all 0.3s ease',
                    '&:hover': {
                        background: 'linear-gradient(135deg, #d35400, #e67e22)',
                        transform: 'scale(1.1)',
                        boxShadow: '0 6px 25px rgba(230, 126, 34, 0.5)',
                    },
                    animation: 'pulse 2s infinite',
                    '@keyframes pulse': {
                        '0%': { boxShadow: '0 4px 20px rgba(230, 126, 34, 0.4)' },
                        '50%': { boxShadow: '0 4px 30px rgba(230, 126, 34, 0.7)' },
                        '100%': { boxShadow: '0 4px 20px rgba(230, 126, 34, 0.4)' },
                    },
                }}
            >
                <SmartToy sx={{ color: '#fff', fontSize: 28 }} />
            </Fab>
        )
    }

    return (
        <Slide direction="up" in={open} mountOnEnter unmountOnExit>
            <Paper
                elevation={16}
                sx={{
                    position: 'fixed',
                    bottom: 28,
                    right: 28,
                    width: 380,
                    height: 520,
                    borderRadius: 3,
                    display: 'flex',
                    flexDirection: 'column',
                    overflow: 'hidden',
                    zIndex: 1300,
                }}
            >
                {/* Header */}
                <Box
                    sx={{
                        background: 'linear-gradient(135deg, #e67e22, #f39c12)',
                        color: '#fff',
                        px: 2,
                        py: 1.5,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'space-between',
                    }}
                >
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                        <Avatar
                            sx={{
                                width: 34,
                                height: 34,
                                bgcolor: 'rgba(255,255,255,0.2)',
                            }}
                        >
                            <SmartToy sx={{ fontSize: 20 }} />
                        </Avatar>
                        <Box>
                            <Typography sx={{ fontWeight: 600, fontSize: 14, lineHeight: 1.2 }}>
                                KLU Assistant
                            </Typography>
                            <Typography sx={{ fontSize: 11, opacity: 0.85 }}>
                                Chatting as {LOGGED_IN_STUDENT}
                            </Typography>
                        </Box>
                    </Box>
                    <IconButton size="small" onClick={() => setOpen(false)} sx={{ color: '#fff' }}>
                        <Close fontSize="small" />
                    </IconButton>
                </Box>

                {/* Messages area */}
                <Box
                    sx={{
                        flexGrow: 1,
                        overflowY: 'auto',
                        px: 2,
                        py: 1.5,
                        bgcolor: '#fafbfc',
                        display: 'flex',
                        flexDirection: 'column',
                        gap: 1.5,
                    }}
                >
                    {messages.map((msg, i) => (
                        <Box
                            key={i}
                            sx={{
                                display: 'flex',
                                justifyContent: msg.role === 'user' ? 'flex-end' : 'flex-start',
                            }}
                        >
                            <Box
                                sx={{
                                    maxWidth: '82%',
                                    px: 1.5,
                                    py: 1,
                                    borderRadius: msg.role === 'user'
                                        ? '14px 14px 4px 14px'
                                        : '14px 14px 14px 4px',
                                    bgcolor: msg.role === 'user' ? '#e67e22' : '#fff',
                                    color: msg.role === 'user' ? '#fff' : '#2c3e50',
                                    fontSize: 13,
                                    lineHeight: 1.5,
                                    boxShadow: msg.role === 'user'
                                        ? '0 2px 8px rgba(230,126,34,0.2)'
                                        : '0 1px 4px rgba(0,0,0,0.06)',
                                    whiteSpace: 'pre-wrap',
                                    wordBreak: 'break-word',
                                }}
                            >
                                {msg.content}
                                {msg.collection && (
                                    <Chip
                                        label={msg.collection}
                                        size="small"
                                        sx={{
                                            mt: 0.8,
                                            height: 20,
                                            fontSize: 10,
                                            bgcolor: '#eef2f7',
                                            color: '#7f8c8d',
                                        }}
                                    />
                                )}
                            </Box>
                        </Box>
                    ))}
                    {loading && (
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                            <CircularProgress size={16} sx={{ color: '#e67e22' }} />
                            <Typography sx={{ fontSize: 12, color: '#999' }}>Thinking...</Typography>
                        </Box>
                    )}
                    <div ref={messagesEndRef} />
                </Box>

                {/* Input area */}
                <Box
                    sx={{
                        px: 1.5,
                        py: 1,
                        borderTop: '1px solid #eee',
                        bgcolor: '#fff',
                    }}
                >
                    <TextField
                        fullWidth
                        variant="outlined"
                        size="small"
                        placeholder="Ask me anything..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyDown={handleKeyDown}
                        disabled={loading}
                        sx={{
                            '& .MuiOutlinedInput-root': {
                                borderRadius: 3,
                                fontSize: 13,
                                bgcolor: '#fafbfc',
                            },
                        }}
                        InputProps={{
                            endAdornment: (
                                <InputAdornment position="end">
                                    <IconButton
                                        onClick={handleSend}
                                        disabled={loading || !input.trim()}
                                        size="small"
                                        sx={{
                                            color: input.trim() ? '#e67e22' : '#ccc',
                                        }}
                                    >
                                        <Send fontSize="small" />
                                    </IconButton>
                                </InputAdornment>
                            ),
                        }}
                    />
                </Box>
            </Paper>
        </Slide>
    )
}
