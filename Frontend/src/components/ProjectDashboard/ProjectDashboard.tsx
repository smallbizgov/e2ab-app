import { Card, CardContent, Typography, Button, Stack } from "@mui/material";
import { Project } from "../../types";

export interface ProjectDashboardProps {
  projects: Project[];
  onCreateProject: (project: Partial<Project>) => void;
  onSelectProject: (projectId: string) => void;
}

export const ProjectDashboard = ({ projects, onCreateProject, onSelectProject }: ProjectDashboardProps) => {
  return (
    <Stack spacing={3}>
      <Stack direction="row" justifyContent="space-between" alignItems="center">
        <Typography variant="h5" sx={{ fontWeight: 700 }}>Projects</Typography>
        <Button variant="contained" onClick={() => onCreateProject({ title: "Untitled Project" })}>New Project</Button>
      </Stack>
      {projects.length === 0 ? (
        <Card variant="outlined">
          <CardContent>
            <Typography color="text.secondary" sx={{ mb: 1 }}>No projects yet.</Typography>
            <Button variant="contained" onClick={() => onCreateProject({ title: "Untitled Project" })}>Create your first project</Button>
          </CardContent>
        </Card>
      ) : (
        <Stack spacing={2}>
          {projects.map((p) => (
            <Card key={p.id} variant="outlined" onClick={() => onSelectProject(p.id)} sx={{ cursor: "pointer" }}>
              <CardContent>
                <Typography variant="h6" sx={{ fontWeight: 600 }}>{p.title}</Typography>
                <Typography variant="body2" color="text.secondary">Status: {p.status}</Typography>
              </CardContent>
            </Card>
          ))}
        </Stack>
      )}
    </Stack>
  );
};

export default ProjectDashboard;
