import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { Alert, Snackbar } from "@mui/material";
import { useApp } from "./context/AppContext";
import Home from "./pages/Home";
import Upload from "./pages/Upload";
import VoiceSetup from "./pages/VoiceSetup";
import AudioGeneration from "./components/AudioGeneration/AudioGeneration";
import AudioPlayer from "./components/AudioPlayer/AudioPlayer";
import Dashboard from "./pages/Dashboard";
import Projects from "./pages/Projects";
import AppShell from "./components/AppShell/AppShell";
import PageTransition from "./components/PageTransition/PageTransition";

function AppContent() {
  const { state, dispatch } = useApp();

  const handleCloseError = () => {
    dispatch({ type: "CLEAR_ERROR" });
  };

  return (
    <>
      <AppShell>
        <PageTransition>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/projects" element={<Projects />} />
            <Route path="/upload" element={<Upload />} />
            <Route path="/voice-setup" element={<VoiceSetup />} />
            <Route path="/audio-generation" element={<AudioGeneration />} />
            <Route path="/audio-player" element={<AudioPlayer />} />
          </Routes>
        </PageTransition>
      </AppShell>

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
