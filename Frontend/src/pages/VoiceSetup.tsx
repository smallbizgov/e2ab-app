import { useNavigate } from "react-router";
import { useApp } from "../context/AppContext";
import VoiceAssignment from "../components/VoiceAssignment/VoiceAssignment";

function VoiceSetup() {
  const { state, dispatch } = useApp();
  const navigate = useNavigate();

  const handleVoiceAssign = (characterId: string, voiceId: string) => {
    dispatch({ type: "ASSIGN_VOICE", payload: { characterId, voiceId } });
  };

  const handleContinue = () => {
    navigate("/audio-generation");
  };

  return (
    <VoiceAssignment
      characters={state.characters}
      voiceAssignments={state.voiceAssignments}
      onVoiceAssign={handleVoiceAssign}
      onContinue={handleContinue}
    />
  );
}

export default VoiceSetup;
