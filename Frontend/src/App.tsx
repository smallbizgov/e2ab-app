import { BrowserRouter as Router, Routes, Route } from "react-router";
import { Container, Typography, Alert, Snackbar } from "@mui/material";
import { useApp } from "./context/AppContext";
import Home from "./pages/Home";
import Upload from "./pages/Upload";
import VoiceSetup from "./pages/VoiceSetup";
import AudioGeneration from "./pages/AudioGeneration";
import AudioPlayer from "./pages/AudioPlayer";

function AppContent() {
  const { state, dispatch } = useApp();

  const handleCloseError = () => {
    dispatch({ type: "GENERATION_ERROR", payload: "" });
  };

  return (
    <>
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Typography variant="h3" component="h1" gutterBottom align="center">
          EtoAudioBook
        </Typography>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/upload" element={<Upload />} />
          <Route path="/voice-setup" element={<VoiceSetup />} />
          <Route path="/audio-generation" element={<AudioGeneration />} />
          <Route path="/audio-player" element={<AudioPlayer />} />
        </Routes>
      </Container>

      <Snackbar
        open={!!state.error}
        autoHideDuration={6000}
        onClose={handleCloseError}
        anchorOrigin={{ vertical: "top", horizontal: "center" }}
      >
        <Alert
          onClose={handleCloseError}
          severity="error"
          sx={{ width: "100%" }}
        >
          {state.error}
        </Alert>
      </Snackbar>
    </>
  );
}

function App() {
  return (
    <Router>
      <AppContent />
    </Router>
  );
}

export default App;
