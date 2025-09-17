import { useEffect, useState } from "react";
import {
  Card,
  CardContent,
  Typography,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Box,
  Button,
  IconButton,
  Chip,
  CircularProgress,
} from "@mui/material";
import { PlayArrow as PlayIcon, Stop as StopIcon } from "@mui/icons-material";
import { Character, Voice } from "../../types";
import { apiService } from "../../services/apiService";

interface VoiceAssignmentProps {
  characters: Character[];
  onVoiceAssign: (characterId: string, voiceId: string) => void;
  voiceAssignments: Record<string, string>;
  onContinue: () => void;
}

function VoiceAssignment({
  characters,
  onVoiceAssign,
  voiceAssignments,
  onContinue,
}: VoiceAssignmentProps) {
  const [availableVoices, setAvailableVoices] = useState<Voice[]>([]);
  const [playingVoice, setPlayingVoice] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const fetchVoices = async () => {
      try {
        setLoading(true);
        const voices = await apiService.getVoices();
        setAvailableVoices(voices);
      } catch (error) {
        console.error("Failed to fetch voices:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchVoices();
  }, []);

  const handleVoiceChange = (characterId: string, voiceId: string) => {
    onVoiceAssign(characterId, voiceId);
  };

  const handlePreviewVoice = (voiceId: string) => {
    if (playingVoice === voiceId) {
      setPlayingVoice(null);
      // Stop audio
    } else {
      setPlayingVoice(voiceId);
      // Play sample audio for the voice
      // For now, just set playing
    }
  };

  const allAssigned = characters.every((char) => voiceAssignments[char.id]);

  return (
    <Box>
      <Typography variant="h6" gutterBottom>
        Assign Voices to Characters
      </Typography>
      <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
        Select a unique voice for each character. Click the play button to
        preview voices.
      </Typography>

      {loading ? (
        <Box sx={{ display: "flex", justifyContent: "center", my: 4 }}>
          <CircularProgress />
        </Box>
      ) : (
        <Box sx={{ display: "flex", flexWrap: "wrap", gap: 2 }}>
          {characters.map((character) => (
            <Box
              key={character.id}
              sx={{ flex: "1 1 300px", maxWidth: "400px" }}
            >
              <Card>
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    {character.name}
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    {character.dialogueCount} lines
                  </Typography>

                  <Box sx={{ mt: 2 }}>
                    <FormControl fullWidth size="small">
                      <InputLabel>Select Voice</InputLabel>
                      <Select
                        value={voiceAssignments[character.id] || ""}
                        onChange={(e) =>
                          handleVoiceChange(character.id, e.target.value)
                        }
                        label="Select Voice"
                      >
                        {availableVoices.map((voice) => (
                          <MenuItem key={voice.name} value={voice.name}>
                            <Box
                              sx={{
                                display: "flex",
                                alignItems: "center",
                                gap: 1,
                              }}
                            >
                              <Typography>{voice.name}</Typography>
                              <Chip
                                label={`${voice.language} ${voice.gender}`}
                                size="small"
                                variant="outlined"
                              />
                            </Box>
                          </MenuItem>
                        ))}
                      </Select>
                    </FormControl>
                  </Box>

                  {voiceAssignments[character.id] && (
                    <Box sx={{ mt: 1 }}>
                      <IconButton
                        size="small"
                        onClick={() =>
                          handlePreviewVoice(voiceAssignments[character.id])
                        }
                        color={
                          playingVoice === voiceAssignments[character.id]
                            ? "secondary"
                            : "primary"
                        }
                      >
                        {playingVoice === voiceAssignments[character.id] ? (
                          <StopIcon />
                        ) : (
                          <PlayIcon />
                        )}
                      </IconButton>
                      <Typography variant="caption" sx={{ ml: 1 }}>
                        Preview
                      </Typography>
                    </Box>
                  )}
                </CardContent>
              </Card>
            </Box>
          ))}
        </Box>
      )}

      <Box sx={{ mt: 4, textAlign: "center" }}>
        <Button
          variant="contained"
          size="large"
          onClick={onContinue}
          disabled={!allAssigned}
        >
          Generate Audiobook
        </Button>
        {!allAssigned && (
          <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
            Please assign voices to all characters before continuing.
          </Typography>
        )}
      </Box>
    </Box>
  );
}

export default VoiceAssignment;
