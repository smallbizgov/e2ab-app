import { createTheme } from "@mui/material/styles";

export const theme = createTheme({
  palette: {
    mode: "dark",
    primary: { main: "#7DF9FF" },
    secondary: { main: "#B26EFF" },
    success: { main: "#00E5A8" },
    warning: { main: "#FFC14D" },
    error: { main: "#FF6B6B" },
    background: { default: "#0B0F14", paper: "rgba(17, 24, 39, 0.7)" },
  },
  shape: { borderRadius: 14 },
  components: {
    MuiPaper: {
      styleOverrides: {
        root: {
          backdropFilter: "blur(10px)",
          border: "1px solid rgba(255,255,255,0.08)",
        },
      },
    },
  },
});

export default theme;
