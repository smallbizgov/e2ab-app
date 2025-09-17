import { createContext, useContext, useReducer, ReactNode } from "react";
import { Character, Voice } from "../types";

interface AppState {
  manuscript: File | null;
  characters: Character[];
  voiceAssignments: Record<string, string>;
  audioUrl: string | null;
  generationStatus: "idle" | "processing" | "completed" | "error";
  progress: number;
  error: string | null;
  voices: Voice[];
}

const initialState: AppState = {
  manuscript: null,
  characters: [],
  voiceAssignments: {},
  audioUrl: null,
  generationStatus: "idle",
  progress: 0,
  error: null,
  voices: [],
};

type AppAction =
  | { type: "UPLOAD_MANUSCRIPT"; payload: File }
  | { type: "SET_CHARACTERS"; payload: Character[] }
  | { type: "ASSIGN_VOICE"; payload: { characterId: string; voiceId: string } }
  | { type: "START_GENERATION" }
  | { type: "UPDATE_PROGRESS"; payload: number }
  | { type: "GENERATION_COMPLETE"; payload: string }
  | { type: "GENERATION_ERROR"; payload: string }
  | { type: "SET_VOICES"; payload: Voice[] }
  | { type: "RESET" }
  | { type: "CLEAR_ERROR" };

function appReducer(state: AppState, action: AppAction): AppState {
  switch (action.type) {
    case "UPLOAD_MANUSCRIPT":
      return { ...state, manuscript: action.payload, error: null };
    case "SET_CHARACTERS":
      return { ...state, characters: action.payload };
    case "ASSIGN_VOICE":
      return {
        ...state,
        voiceAssignments: {
          ...state.voiceAssignments,
          [action.payload.characterId]: action.payload.voiceId,
        },
      };
    case "START_GENERATION":
      return {
        ...state,
        generationStatus: "processing",
        progress: 0,
        error: null,
      };
    case "UPDATE_PROGRESS":
      return { ...state, progress: action.payload };
    case "GENERATION_COMPLETE":
      return {
        ...state,
        generationStatus: "completed",
        audioUrl: action.payload,
        progress: 100,
      };
    case "GENERATION_ERROR":
      return { ...state, generationStatus: "error", error: action.payload };
    case "SET_VOICES":
      return { ...state, voices: action.payload };
    case "RESET":
      return initialState;
    case "CLEAR_ERROR":
      return { ...state, error: null };
    default:
      return state;
  }
}

const AppContext = createContext<{
  state: AppState;
  dispatch: React.Dispatch<AppAction>;
} | null>(null);

export const AppProvider = ({ children }: { children: ReactNode }) => {
  const [state, dispatch] = useReducer(appReducer, initialState);

  return (
    <AppContext.Provider value={{ state, dispatch }}>
      {children}
    </AppContext.Provider>
  );
};

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error("useApp must be used within an AppProvider");
  }
  return context;
};
