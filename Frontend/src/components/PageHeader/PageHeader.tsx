import { Box, Typography, Breadcrumbs, Link as MLink } from "@mui/material";

interface PageHeaderProps {
  title: string;
  subtitle?: string;
  crumbs?: Array<{ label: string; href?: string }>;
  actions?: React.ReactNode;
}

export const PageHeader = ({ title, subtitle, crumbs, actions }: PageHeaderProps) => {
  return (
    <Box sx={{ mb: 3, display: "flex", alignItems: "center", gap: 2, flexWrap: "wrap" }}>
      <Box sx={{ flex: 1 }}>
        {crumbs && crumbs.length > 0 && (
          <Breadcrumbs sx={{ color: "text.secondary", mb: 0.5 }}>
            {crumbs.map((c, idx) => (
              <MLink
                key={idx}
                underline={c.href ? "hover" : "none"}
                color="inherit"
                href={c.href}
                sx={{ cursor: c.href ? "pointer" : "default" }}
              >
                {c.label}
              </MLink>
            ))}
          </Breadcrumbs>
        )}
        <Typography variant="h4" sx={{ fontWeight: 700 }}>
          {title}
        </Typography>
        {subtitle && (
          <Typography variant="body2" color="text.secondary">
            {subtitle}
          </Typography>
        )}
      </Box>
      {actions}
    </Box>
  );
};

export default PageHeader;
