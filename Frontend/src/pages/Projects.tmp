import { useCallback } from "react";
import { useNavigate } from "react-router-dom";
import PageHeader from "../components/PageHeader/PageHeader";
import ProjectDashboard from "../components/ProjectDashboard/ProjectDashboard";
import { useProjects } from "../context/ProjectContext";

export default function Projects() {
  const navigate = useNavigate();
  const { projects, createProject } = useProjects();

  const onCreateProject = useCallback(async () => {
    const p = await createProject({ title: "Untitled Project" });
    navigate(`/projects/${p.id}`);
  }, [createProject, navigate]);

  const onSelectProject = useCallback((projectId: string) => {
    navigate(`/projects/${projectId}`);
  }, [navigate]);

  return (
    <>
      <PageHeader
        title="Projects"
        subtitle="Manage your audiobook projects"
        crumbs={[{ label: "Home", href: "/" }, { label: "Projects" }]}
      />
      <ProjectDashboard
        projects={projects}
        onCreateProject={() => void onCreateProject()}
        onSelectProject={onSelectProject}
      />
    </>
  );
}
