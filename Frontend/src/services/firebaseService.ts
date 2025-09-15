import {
  collection,
  addDoc,
  doc,
  getDoc,
  query,
  where,
  orderBy,
  getDocs,
  Timestamp,
} from "firebase/firestore";
import { ref, uploadBytes, getDownloadURL } from "firebase/storage";
import { httpsCallable } from "firebase/functions";
import { db, storage, functions, auth } from "../config/firebase";
import { Project, Character } from "../types/firestore";

interface Voice {
  name: string;
  languageCode: string;
  gender: string;
}



export class FirebaseService {
  // Project management
  async createProject(title: string, text: string): Promise<string> {
    const userId = auth.currentUser?.uid;
    if (!userId) throw new Error("User not authenticated.");
    
    try {
      const projectRef = await addDoc(collection(db, "projects"), {
        userId,
        title,
        originalText: text,
        status: "draft",
        createdAt: Timestamp.now(),
        updatedAt: Timestamp.now(),
      });
      return projectRef.id;
    } catch (error) {
      console.error('Error creating project:', error);
      throw new Error('Failed to create project');
    }
  }

  async getProject(projectId: string): Promise<Project | null> {
    const projectDoc = await getDoc(doc(db, "projects", projectId));
    return projectDoc.exists()
      ? ({ id: projectDoc.id, ...projectDoc.data() } as Project)
      : null;
  }

  async getUserProjects(): Promise<Project[]> {
    const userId = auth.currentUser?.uid;
    if (!userId) return [];

    const q = query(
      collection(db, "projects"),
      where("userId", "==", userId),
      orderBy("createdAt", "desc")
    );
    const querySnapshot = await getDocs(q);
    return querySnapshot.docs.map(
      (doc) => ({ id: doc.id, ...doc.data() }) as Project
    );
  }

  // Cloud Functions
  async detectCharacters(
    file: File
  ): Promise<{ projectId: string; characters: Character[] }> {
    try {
      const detectRoles = httpsCallable(functions, "detect_roles");

      // Convert file to base64 for Cloud Functions
      const fileContent = await this.fileToBase64(file);
      
      const result = await detectRoles({
        fileName: file.name,
        fileContent: fileContent,
        contentType: file.type
      });
      return result.data as { projectId: string; characters: Character[] };
    } catch (error) {
      console.error('Error detecting characters:', error);
      throw new Error('Failed to detect characters');
    }
  }

  private fileToBase64(file: File): Promise<string> {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.readAsDataURL(file);
      reader.onload = () => {
        const result = reader.result as string;
        resolve(result.split(',')[1]); // Remove data:type;base64, prefix
      };
      reader.onerror = error => reject(error);
    });
  }

  async getAvailableVoices(): Promise<Voice[]> {
    try {
      const getVoices = httpsCallable(functions, "get_voices");
      const result = await getVoices();
      return result.data as Voice[];
    } catch (error) {
      console.error('Error getting voices:', error);
      throw new Error('Failed to get available voices');
    }
  }

  async synthesizeAudio(
    projectId: string,
    voiceAssignments: Record<string, string>
  ): Promise<string> {
    try {
      const synthesize = httpsCallable(functions, "synthesize_audio");
      const result = await synthesize({ projectId, voiceAssignments });
      
      interface SynthesizeResponse {
        jobId: string;
      }
      return (result.data as SynthesizeResponse).jobId;
    } catch (error) {
      console.error('Error synthesizing audio:', error);
      throw new Error('Failed to synthesize audio');
    }
  }

  // File storage
  async uploadManuscript(file: File, projectId: string): Promise<string> {
    const userId = auth.currentUser?.uid;
    if (!userId) throw new Error("User not authenticated.");

    const path = `users/${userId}/manuscripts/${projectId}/${file.name}`;
    const storageRef = ref(storage, path);
    const snapshot = await uploadBytes(storageRef, file);
    return getDownloadURL(snapshot.ref);
  }
}

// Export a singleton instance of the service
export const firebaseService = new FirebaseService();
