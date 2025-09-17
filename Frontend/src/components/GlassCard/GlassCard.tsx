import { Box, BoxProps } from "@mui/material";

export const GlassCard = (props: BoxProps) => (
  <Box
    {...props}
    sx={{
      p: 2.5,
      borderRadius: 3,
      bgcolor: "background.paper",
      border: "1px solid",
      borderColor: "rgba(255,255,255,0.08)",
      backdropFilter: "blur(10px)",
      boxShadow:
        "0 10px 30px rgba(0,0,0,0.35), 0 0 0 1px rgba(125,249,255,0.08) inset",
      transition: "transform 220ms ease, box-shadow 220ms ease",
      "&:hover": {
        transform: "translateY(-3px)",
        boxShadow:
          "0 16px 44px rgba(0,0,0,0.5), 0 0 0 1px rgba(125,249,255,0.14) inset",
      },
      ...props.sx,
    }}
  />
);

export default GlassCard;
