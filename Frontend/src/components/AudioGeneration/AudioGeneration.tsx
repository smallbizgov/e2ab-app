import { useEffect, useState } from "react";
import { useNavigate } from "react-router";
import {
  Box,
  Typography,
  LinearProgress,
  Card,
  CardContent,
  Button,
} from "@mui/material";
import { useApp } from "../../context/AppContext";
import { apiService } from "../../services/apiService";

function AudioGeneration() {
  const { state, dispatch } = useApp();
  const navigate = useNavigate();
  const [jobId, setJobId] = useState<string | null>(null);

  useEffect(() => {
    const startSynthesis = async () => {
      if (!state.manuscript) return;

      try {
        dispatch({ type: "START_GENERATION" });

        const text = await state.manuscript.text();
        const response = await apiService.synthesizeAudio({
          characters: state.characters,
          voiceAssignments: state.voiceAssignments,
          text,
        });

        setJobId(response.jobId);
      } catch (error) {
        dispatch({
          type: "GENERATION_ERROR",
          payload: error instanceof Error ? error.message : "Synthesis failed",
        });
      }
    };

    startSynthesis();
  }, [state.manuscript, state.characters, state.voiceAssignments, dispatch]);

  useEffect(() => {
    if (!jobId) return;

    const pollProgress = async () => {
      try {
        const progress = await apiService.getProgress(jobId);

        dispatch({ type: "UPDATE_PROGRESS", payload: progress.progress });

        if (progress.status === "completed") {
          // Assume audioUrl is returned or known
          dispatch({
            type: "GENERATION_COMPLETE",
            payload: "mock-audio-url.mp3",
          });
          navigate("/audio-player");
        } else if (progress.status === "failed") {
          dispatch({
            type: "GENERATION_ERROR",
            payload: "Generation failed",
          });
        }
      } catch (error) {
        console.error("Progress check failed:", error);
      }
    };

    const interval = setInterval(pollProgress, 2000); // Poll every 2 seconds

    return () => clearInterval(interval);
  }, [jobId, dispatch, navigate]);

  const handleCancel = () => {
    // Cancel logic if needed
    navigate("/voice-setup");
  };

  return (
    <Box>
      <Typography variant="h5" gutterBottom>
        Generating Your Audiobook
      </Typography>

      <Card sx={{ maxWidth: 600, mx: "auto", mt: 4 }}>
        <CardContent>
          <Typography variant="body1" sx={{ mb: 2 }}>
            Processing your manuscript with assigned voices...
          </Typography>

          <LinearProgress
            variant="determinate"
            value={state.progress}
            sx={{ height: 10, borderRadius: 5, mb: 2 }}
          />

          <Typography variant="body2" color="text.secondary" align="center">
            {state.progress}% Complete
          </Typography>

          {state.generationStatus === "error" && (
            <Typography variant="body2" color="error" sx={{ mt: 2 }}>
              {state.error}
            </Typography>
          )}
        </CardContent>
      </Card>

      <Box sx={{ textAlign: "center", mt: 4 }}>
        <Button variant="outlined" onClick={handleCancel}>
          Cancel
        </Button>
      </Box>
    </Box>
  );
}

export default AudioGeneration;
