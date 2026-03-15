import {
    Box, Drawer, List, ListItemButton, ListItemIcon, ListItemText,
    Typography, Divider,
} from '@mui/material'
import {
    Home, School, EventNote, TrendingUp, MenuBook, Code,
    FactCheck, CreditCard, Hotel, ConfirmationNumber,
    Business, LibraryBooks, Grade, Devices, Person,
    Psychology, Quiz, LocalShipping, Feedback, Apartment,
} from '@mui/icons-material'

const SIDEBAR_WIDTH = 240

const menuItems = [
    { text: 'Home', icon: <Home /> },
    { text: 'Academic Registration', icon: <School />, hasSubmenu: true },
    { text: 'Attendance Register', icon: <EventNote /> },
    { text: 'Career Choice', icon: <TrendingUp /> },
    { text: 'Courses', icon: <MenuBook />, hasSubmenu: true },
    { text: 'CRT', icon: <Code />, hasSubmenu: true },
    { text: 'Counselling Diary', icon: <FactCheck /> },
    { text: 'Clubs/Activities', icon: <Devices /> },
    { text: 'Exam Section', icon: <Quiz />, hasSubmenu: true },
    { text: 'Feedback', icon: <Feedback /> },
    { text: 'Fee Payments', icon: <CreditCard />, hasSubmenu: true },
    { text: 'Hostel Management', icon: <Hotel />, hasSubmenu: true },
    { text: 'Hallticket', icon: <ConfirmationNumber /> },
    { text: 'Infrastructure Related', icon: <Apartment />, hasSubmenu: true },
    { text: 'Library', icon: <LibraryBooks /> },
    { text: 'My CGPA', icon: <Grade /> },
    { text: 'Nodue', icon: <Devices /> },
    { text: 'Profile', icon: <Person />, hasSubmenu: true },
    { text: 'Psychometric Tests', icon: <Psychology /> },
    { text: 'Quizes', icon: <Quiz />, hasSubmenu: true },
    { text: 'Registrar Office', icon: <Business /> },
    { text: 'My Transportation', icon: <LocalShipping /> },
]

export default function Sidebar({ open }) {
    return (
        <Drawer
            variant="persistent"
            open={open}
            sx={{
                width: SIDEBAR_WIDTH,
                flexShrink: 0,
                '& .MuiDrawer-paper': {
                    width: SIDEBAR_WIDTH,
                    boxSizing: 'border-box',
                    bgcolor: '#fdfefe',
                    borderRight: '1px solid #e0e0e0',
                    overflowX: 'hidden',
                },
            }}
        >
            {/* Logo area */}
            <Box
                sx={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: 1,
                    px: 2,
                    py: 1.5,
                    borderBottom: '1px solid #e0e0e0',
                    bgcolor: '#fff',
                }}
            >
                <Box
                    sx={{
                        width: 32,
                        height: 32,
                        borderRadius: '50%',
                        background: 'linear-gradient(135deg, #e67e22, #f1c40f)',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                    }}
                >
                    <Typography sx={{ color: '#fff', fontWeight: 800, fontSize: 14 }}>
                        K
                    </Typography>
                </Box>
                <Typography
                    variant="subtitle1"
                    sx={{
                        fontWeight: 700,
                        fontStyle: 'italic',
                        color: '#c0392b',
                        letterSpacing: 0.5,
                    }}
                >
                    KLERP
                </Typography>
            </Box>

            {/* Menu items */}
            <List dense sx={{ pt: 0.5 }}>
                {menuItems.map((item, index) => (
                    <ListItemButton
                        key={index}
                        sx={{
                            py: 0.6,
                            px: 2,
                            '&:hover': {
                                bgcolor: '#fef9e7',
                            },
                            ...(index === 0 && {
                                bgcolor: '#fef9e7',
                                borderLeft: '3px solid #e67e22',
                            }),
                        }}
                    >
                        <ListItemIcon
                            sx={{ minWidth: 32, color: index === 0 ? '#e67e22' : '#5d6d7e' }}
                        >
                            {item.icon}
                        </ListItemIcon>
                        <ListItemText
                            primary={item.text}
                            primaryTypographyProps={{
                                fontSize: 13,
                                color: index === 0 ? '#e67e22' : '#2c3e50',
                                fontWeight: index === 0 ? 600 : 400,
                            }}
                        />
                        {item.hasSubmenu && (
                            <Typography sx={{ fontSize: 12, color: '#aaa' }}>›</Typography>
                        )}
                    </ListItemButton>
                ))}
            </List>
        </Drawer>
    )
}
