import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { Project, ProjectData } from "../types";
import { apiService } from "../services/apiService";

interface ProjectContextType {
  projects: Project[];
  currentProject: Project | null;
  loading: boolean;
  error: string | null;
  refresh: () => Promise<void>;
  setCurrentProject: (project: Project | null) => void;
  createProject: (data: ProjectData) => Promise<Project>;
  updateProject: (id: string, data: Partial<Project>) => Promise<Project>;
}

const ProjectContext = createContext<ProjectContextType | undefined>(undefined);

export const ProjectProvider: React.FC<React.PropsWithChildren> = ({ children }) => {
  const [projects, setProjects] = useState<Project[]>([]);
  const [currentProject, setCurrentProject] = useState<Project | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const refresh = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const list = await apiService.getProjects();
      setProjects(list);
      if (currentProject) {
        const updated = list.find(p => p.id === currentProject.id) || null;
        setCurrentProject(updated);
      }
    } catch (e: any) {
      setError(e?.message || "Failed to load projects");
    } finally {
      setLoading(false);
    }
  }, [currentProject]);

  useEffect(() => {
    void refresh();
  }, [refresh]);

  const createProject = useCallback(async (data: ProjectData) => {
    const created = await apiService.createProject(data);
    setProjects(prev => [created, ...prev]);
    setCurrentProject(created);
    return created;
  }, []);

  const updateProject = useCallback(async (id: string, data: Partial<Project>) => {
    const updated = await apiService.updateProject(id, data);
    setProjects(prev => prev.map(p => (p.id === id ? updated : p)));
    if (currentProject?.id === id) setCurrentProject(updated);
    return updated;
  }, [currentProject]);

  const value = useMemo<ProjectContextType>(() => ({
    projects,
    currentProject,
    loading,
    error,
    refresh,
    setCurrentProject,
    createProject,
    updateProject,
  }), [projects, currentProject, loading, error, refresh, createProject, updateProject]);

  return (
    <ProjectContext.Provider value={value}>{children}</ProjectContext.Provider>
  );
};

export const useProjects = (): ProjectContextType => {
  const ctx = useContext(ProjectContext);
  if (!ctx) throw new Error("useProjects must be used within ProjectProvider");
  return ctx;
};
