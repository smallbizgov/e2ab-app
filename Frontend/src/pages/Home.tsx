import { Button, Typography, Box } from "@mui/material";
import { useNavigate } from "react-router";

function Home() {
  const navigate = useNavigate();

  return (
    <Box textAlign="center" sx={{ py: 8 }}>
      <Typography variant="h4" gutterBottom>
        Welcome to EtoAudioBook
      </Typography>
      <Typography variant="body1" sx={{ mb: 4 }}>
        Convert your manuscripts into multi-voice audiobooks using AI-powered
        speech synthesis.
      </Typography>
      <Button
        variant="contained"
        size="large"
        onClick={() => navigate("/upload")}
      >
        Get Started
      </Button>
    </Box>
  );
}

export default Home;
