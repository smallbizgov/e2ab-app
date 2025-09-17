import { AppBar, Toolbar, Typography, Box, Container, IconButton, Button, Stack } from "@mui/material";
import MenuIcon from "@mui/icons-material/Menu";
import { PropsWithChildren } from "react";

export const AppShell = ({ children }: PropsWithChildren) => {
  return (
    <Box sx={{ minHeight: "100vh", bgcolor: "background.default" }}>
      <AppBar
        position="sticky"
        color="transparent"
        sx={{
          backdropFilter: "blur(10px)",
          borderBottom: "1px solid rgba(255,255,255,0.08)",
          backgroundImage: "none",
          bgcolor: "rgba(11,15,20,0.7)",
        }}
      >
        <Toolbar>
          <IconButton edge="start" color="inherit" sx={{ mr: 1 }} aria-label="menu">
            <MenuIcon />
          </IconButton>
          <Typography variant="h6" sx={{ fontWeight: 700, letterSpacing: 0.5 }}>
            Chunk Flow
          </Typography>
          <Box sx={{ flex: 1 }} />
          <Stack direction="row" spacing={1}>
            <Button color="inherit" href="/dashboard">Dashboard</Button>
            <Button color="inherit" href="/projects">Projects</Button>
            <Button color="inherit" href="/upload">Upload</Button>
          </Stack>
        </Toolbar>
      </AppBar>
      <Container maxWidth="lg" sx={{ py: 4 }}>{children}</Container>
      <Box component="footer" sx={{ py: 1.5, borderTop: "1px solid rgba(255,255,255,0.08)", mt: "auto" }}>
        <Container maxWidth="lg">
          <Typography variant="caption" color="text.secondary">
            © {new Date().getFullYear()} Chunk Flow
          </Typography>
        </Container>
      </Box>
    </Box>
  );
};

export default AppShell;
