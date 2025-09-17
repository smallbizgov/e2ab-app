import axios from "axios";
import { Character, Voice, SynthesizeResponse, Project, ProjectData } from "../types";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:5001/etoaudiobook-app/us-central1";

const api = axios.create({
  baseURL: API_BASE,
  headers: { "Content-Type": "application/json" },
  timeout: 30000
});

// Add response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error);
    if (error.response) {
      throw new Error(`Server error: ${error.response.status}`);
    } else if (error.request) {
      throw new Error('Network error: Unable to reach server');
    } else {
      throw new Error('Request error: ' + error.message);
    }
  }
);

export const apiService = {
  // Projects
  createProject: async (project: ProjectData): Promise<Project> => {
    const response = await api.post("/projects", project);
    return response.data as Project;
  },
  getProjects: async (): Promise<Project[]> => {
    const response = await api.get("/projects");
    return response.data as Project[];
  },
  updateProject: async (id: string, data: Partial<Project>): Promise<Project> => {
    const response = await api.patch(`/projects/${id}`, data);
    return response.data as Project;
  },

  // Role detection and voices
  detectRoles: async (file: File): Promise<Character[]> => {
    try {
      const formData = new FormData();
      formData.append("file", file);
      const response = await api.post("/detect_roles", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      return response.data.characters;
    } catch (error) {
      console.error('Error detecting roles:', error);
      throw error;
    }
  },

  getVoices: async (): Promise<Voice[]> => {
    try {
      const response = await api.get("/voices");
      return response.data.voices;
    } catch (error) {
      console.error('Error getting voices:', error);
      throw error;
    }
  },

  synthesizeAudio: async (data: {
    characters: Character[];
    voiceAssignments: Record<string, string>;
    text: string;
  }): Promise<SynthesizeResponse> => {
    try {
      const response = await api.post("/synthesize", data);
      return response.data;
    } catch (error) {
      console.error('Error synthesizing audio:', error);
      throw error;
    }
  },

  getProgress: async (
    jobId: string
  ): Promise<{ progress: number; status: string }> => {
    try {
      const response = await api.get(`/progress/${jobId}`);
      return response.data;
    } catch (error) {
      console.error('Error getting progress:', error);
      throw error;
    }
  },
};
