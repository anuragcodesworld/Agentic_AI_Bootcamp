import { Box, Typography, Paper, Grid } from '@mui/material'
import {
    Description, EmojiEvents, Groups, Extension,
} from '@mui/icons-material'

const dashboardCards = [
    {
        title: 'Journals & Conferences',
        count: 0,
        icon: <Description sx={{ fontSize: 36, color: '#fff' }} />,
        bgcolor: '#3498db',
    },
    {
        title: 'Awards & Recognitions',
        count: 0,
        icon: <EmojiEvents sx={{ fontSize: 36, color: '#fff' }} />,
        bgcolor: '#e67e22',
    },
    {
        title: 'Workshops, Seminars & Guest Lectures',
        count: 0,
        icon: <Groups sx={{ fontSize: 36, color: '#fff' }} />,
        bgcolor: '#27ae60',
    },
    {
        title: 'Projects & Consultancy',
        count: 0,
        icon: <Extension sx={{ fontSize: 36, color: '#fff' }} />,
        bgcolor: '#2ecc71',
    },
]

export default function Dashboard() {
    return (
        <Box sx={{ flexGrow: 1, p: 3 }}>
            {/* Welcome message */}
            <Typography
                variant="h6"
                sx={{
                    textAlign: 'center',
                    mb: 4,
                    color: '#2c3e50',
                    fontWeight: 400,
                }}
            >
                Welcome <strong>2500032073</strong>
            </Typography>

            {/* Cards grid */}
            <Grid container spacing={3} justifyContent="center" sx={{ maxWidth: 700, mx: 'auto' }}>
                {dashboardCards.map((card, index) => (
                    <Grid item xs={12} sm={6} key={index}>
                        <Paper
                            elevation={0}
                            sx={{
                                p: 3,
                                border: '1px solid #e8e8e8',
                                borderRadius: 2,
                                textAlign: 'center',
                                position: 'relative',
                                transition: 'all 0.2s ease',
                                '&:hover': {
                                    boxShadow: '0 4px 12px rgba(0,0,0,0.08)',
                                    transform: 'translateY(-2px)',
                                },
                            }}
                        >
                            {/* Icon circle */}
                            <Box
                                sx={{
                                    width: 60,
                                    height: 60,
                                    borderRadius: '50%',
                                    bgcolor: card.bgcolor,
                                    display: 'flex',
                                    alignItems: 'center',
                                    justifyContent: 'center',
                                    mx: 'auto',
                                    mb: 2,
                                }}
                            >
                                {card.icon}
                            </Box>

                            {/* Title */}
                            <Typography
                                sx={{
                                    fontSize: 13,
                                    color: '#2980b9',
                                    mb: 1.5,
                                    lineHeight: 1.3,
                                }}
                            >
                                {card.title}
                            </Typography>

                            {/* Count badge */}
                            <Box
                                sx={{
                                    position: 'absolute',
                                    bottom: 12,
                                    right: 16,
                                    bgcolor: card.bgcolor,
                                    color: '#fff',
                                    borderRadius: 1.5,
                                    px: 1.5,
                                    py: 0.3,
                                    fontSize: 13,
                                    fontWeight: 600,
                                }}
                            >
                                {card.count}
                            </Box>
                        </Paper>
                    </Grid>
                ))}
            </Grid>

            {/* Footer */}
            <Typography
                sx={{
                    textAlign: 'center',
                    fontSize: 11,
                    color: '#999',
                    mt: 6,
                    pb: 2,
                }}
            >
                © 2019 by K L Deemed to be University. All Rights Reserved. 📧 erp1
            </Typography>
        </Box>
    )
}
