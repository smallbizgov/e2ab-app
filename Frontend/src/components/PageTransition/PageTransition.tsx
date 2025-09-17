import { useLocation } from "react-router-dom";
import { useEffect, useRef, PropsWithChildren } from "react";
import { Box } from "@mui/material";

export const PageTransition = ({ children }: PropsWithChildren) => {
  const ref = useRef<HTMLDivElement>(null);
  const { pathname } = useLocation();

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    el.animate(
      [
        { opacity: 0, transform: "translateY(6px)" },
        { opacity: 1, transform: "translateY(0)" },
      ],
      { duration: 260, easing: "cubic-bezier(.2,.8,.2,1)" }
    );
  }, [pathname]);

  return (
    <Box ref={ref} sx={{ minHeight: "100%", willChange: "transform, opacity" }}>
      {children}
    </Box>
  );
};

export default PageTransition;
