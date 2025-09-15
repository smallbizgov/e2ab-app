import { Typography, Box, Button, CircularProgress } from "@mui/material";
import { useNavigate } from "react-router";
import { useApp } from "../context/AppContext";
import { apiService } from "../services/apiService";
import FileUpload from "../components/FileUpload/FileUpload";

function Upload() {
  const { state, dispatch } = useApp();
  const navigate = useNavigate();

  const handleFileSelect = async (file: File) => {
    dispatch({ type: "UPLOAD_MANUSCRIPT", payload: file });

    try {
      const characters = await apiService.detectRoles(file);
      dispatch({ type: "SET_CHARACTERS", payload: characters });
      navigate("/voice-setup");
    } catch (error) {
      dispatch({
        type: "GENERATION_ERROR",
        payload:
          error instanceof Error
            ? error.message
            : "Failed to detect characters",
      });
    }
  };

  const handleContinue = () => {
    if (state.manuscript && state.characters.length > 0) {
      navigate("/voice-setup");
    }
  };

  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Upload Manuscript
      </Typography>
      <Typography variant="body1" sx={{ mb: 4 }}>
        Upload your manuscript in .md or .txt format to begin creating your
        audiobook.
      </Typography>

      <FileUpload onFileSelect={handleFileSelect} />

      {state.manuscript && (
        <Box sx={{ mt: 4 }}>
          <Typography variant="body2" color="text.secondary">
            Selected file: {state.manuscript.name}
          </Typography>
          {state.characters.length > 0 && (
            <Typography variant="body2" color="primary" sx={{ mt: 1 }}>
              {state.characters.length} characters detected
            </Typography>
          )}
          <Button
            variant="contained"
            onClick={handleContinue}
            sx={{ mt: 2 }}
            disabled={state.characters.length === 0}
          >
            Continue to Voice Setup
          </Button>
        </Box>
      )}

      {state.generationStatus === "processing" && (
        <Box sx={{ mt: 4, display: "flex", alignItems: "center" }}>
          <CircularProgress size={20} sx={{ mr: 2 }} />
          <Typography>Detecting characters...</Typography>
        </Box>
      )}

      {state.error && (
        <Typography variant="body2" color="error" sx={{ mt: 2 }}>
          {state.error}
        </Typography>
      )}
    </Box>
  );
}

export default Upload;
