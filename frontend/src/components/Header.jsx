import {
    AppBar, Toolbar, IconButton, Typography, Box,
    InputBase, Avatar,
} from '@mui/material'
import { Menu, Search, Notifications, Settings, AccountCircle } from '@mui/icons-material'

export default function Header({ onMenuClick }) {
    return (
        <AppBar
            position="sticky"
            elevation={1}
            sx={{
                bgcolor: '#fff',
                color: '#2c3e50',
                borderBottom: '1px solid #e0e0e0',
            }}
        >
            <Toolbar sx={{ minHeight: '52px !important', px: 2 }}>
                {/* Menu toggle */}
                <IconButton edge="start" onClick={onMenuClick} sx={{ mr: 1 }}>
                    <Menu />
                </IconButton>

                {/* KL logos */}
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mr: 3 }}>
                    <Box
                        sx={{
                            px: 1.5,
                            py: 0.3,
                            border: '2px solid #e67e22',
                            borderRadius: 1,
                            display: 'flex',
                            alignItems: 'center',
                        }}
                    >
                        <Typography
                            sx={{
                                fontWeight: 800,
                                fontSize: 14,
                                color: '#e67e22',
                                letterSpacing: 1,
                            }}
                        >
                            KL
                        </Typography>
                    </Box>
                    <Box
                        sx={{
                            px: 1.5,
                            py: 0.3,
                            border: '2px solid #27ae60',
                            borderRadius: 1,
                            display: 'flex',
                            alignItems: 'center',
                        }}
                    >
                        <Typography
                            sx={{
                                fontWeight: 800,
                                fontSize: 14,
                                color: '#27ae60',
                                letterSpacing: 1,
                            }}
                        >
                            KLH
                        </Typography>
                    </Box>
                </Box>

                {/* Search bar */}
                <Box
                    sx={{
                        display: 'flex',
                        alignItems: 'center',
                        bgcolor: '#f8f9fa',
                        border: '1px solid #ddd',
                        borderRadius: 3,
                        px: 1.5,
                        py: 0.3,
                        flexGrow: 1,
                        maxWidth: 400,
                        mx: 'auto',
                    }}
                >
                    <Search sx={{ color: '#e67e22', fontSize: 20, mr: 1 }} />
                    <InputBase
                        placeholder="Search...(Beta version)"
                        sx={{ fontSize: 13, flexGrow: 1 }}
                    />
                </Box>

                {/* Right section */}
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, ml: 'auto' }}>
                    <IconButton size="small">
                        <Settings sx={{ fontSize: 20, color: '#7f8c8d' }} />
                    </IconButton>
                    <IconButton size="small">
                        <Notifications sx={{ fontSize: 20, color: '#7f8c8d' }} />
                    </IconButton>
                    <Box
                        sx={{
                            display: 'flex',
                            alignItems: 'center',
                            gap: 0.8,
                            ml: 1,
                            cursor: 'pointer',
                        }}
                    >
                        <Avatar
                            sx={{
                                width: 30,
                                height: 30,
                                bgcolor: '#3498db',
                                fontSize: 14,
                            }}
                        >
                            A
                        </Avatar>
                        <Typography sx={{ fontSize: 13, color: '#2c3e50', fontWeight: 500 }}>
                            2500032073 ▾
                        </Typography>
                    </Box>
                </Box>
            </Toolbar>
        </AppBar>
    )
}
