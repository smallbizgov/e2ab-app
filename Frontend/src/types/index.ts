import { Timestamp } from "firebase/firestore";

// Main Firestore document types
export interface Project {
  id: string;
  userId: string;
  title: string;
  originalText: string;
  characters: Character[];
  voiceAssignments?: Record<string, string>;
  status: "draft" | "processing" | "completed" | "failed";
  createdAt: Timestamp;
  updatedAt: Timestamp;
  audioUrl?: string;
}

export type ProjectData = Partial<
  Pick<Project, "title" | "originalText" | "voiceAssignments" | "characters">
> & {
  title: string;
};

export interface GenerationJob {
  id: string;
  projectId: string;
  userId: string;
  status: "queued" | "processing" | "completed" | "failed";
  progress: number;
  estimatedTimeRemaining?: number;
  errorMessage?: string;
  createdAt: Timestamp;
  completedAt?: Timestamp;
}

// Sub-document / embedded types
export interface Character {
  id: string;
  name: string;
  dialogueCount: number;
  firstAppearance: number;
}

// Types for API responses from Cloud Functions
export interface DetectRolesResponse {
  projectId: string;
  characters: Character[];
}

export interface Voice {
  name: string;
  language: string;
  gender: string;
  natural: boolean;
}

export interface GetVoicesResponse {
  voices: Voice[];
}

export interface SynthesizeResponse {
  jobId: string;
  estimated_time: number;
}

export interface AudioSegment {
  id: string;
  text: string;
  character: string;
  voiceId: string;
  audioUrl?: string;
  duration?: number;
}
