import { Typography, Button, Stack, Box } from "@mui/material";
import GlassCard from "../components/GlassCard/GlassCard";
import PageHeader from "../components/PageHeader/PageHeader";

const Stat = ({ label, value }: { label: string; value: string }) => (
  <GlassCard sx={{ p: 3 }}>
    <Typography variant="overline" color="text.secondary">
      {label}
    </Typography>
    <Typography variant="h4" sx={{ fontWeight: 700 }}>
      {value}
    </Typography>
  </GlassCard>
);

export default function Dashboard() {
  return (
    <>
      <PageHeader
        title="Dashboard"
        subtitle="Overview of your audiobook production pipeline"
        crumbs={[{ label: "Home", href: "/" }, { label: "Dashboard" }]}
        actions={
          <Stack direction="row" spacing={1}>
            <Button variant="contained" color="primary" href="/upload">
              New Project
            </Button>
            <Button
              variant="outlined"
              color="secondary"
              href="/audio-generation"
            >
              View Jobs
            </Button>
          </Stack>
        }
      />
      <Stack spacing={3}>
        <Stack direction={{ xs: "column", md: "row" }} spacing={3}>
          <Box sx={{ flex: 1 }}>
            <Stat label="Projects" value="—" />
          </Box>
          <Box sx={{ flex: 1 }}>
            <Stat label="Manuscripts" value="—" />
          </Box>
          <Box sx={{ flex: 1 }}>
            <Stat label="Audio Hours" value="—" />
          </Box>
          <Box sx={{ flex: 1 }}>
            <Stat label="Active Jobs" value="—" />
          </Box>
        </Stack>
        <GlassCard sx={{ p: 3 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            Recent Activity
          </Typography>
          <Typography variant="body2" color="text.secondary">
            No recent activity yet.
          </Typography>
        </GlassCard>
      </Stack>
    </>
  );
}
