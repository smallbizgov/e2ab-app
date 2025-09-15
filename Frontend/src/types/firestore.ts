import { Timestamp } from 'firebase/firestore';

export interface Character {
  name: string;
  dialogueCount: number;
  firstAppearance: number;
  voiceId?: string;
}

export interface Project {
  id: string;
  userId: string;
  title: string;
  originalText: string;
  status: 'draft' | 'processing' | 'completed' | 'error';
  createdAt: Timestamp;
  updatedAt: Timestamp;
  characters?: Character[];
  audioSegments?: AudioSegment[];
}

export interface AudioSegment {
  id: string;
  text: string;
  character: string;
  voiceId: string;
  audioUrl?: string;
  duration?: number;
}

export interface GenerationJob {
  id: string;
  projectId: string;
  userId: string;
  status: 'pending' | 'processing' | 'completed' | 'error';
  progress: number;
  createdAt: Timestamp;
  completedAt?: Timestamp;
  errorMessage?: string;
}