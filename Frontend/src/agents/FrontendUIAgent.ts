// src/agents/FrontendUIAgent.ts

import { ThemeOptions } from "@mui/material/styles";
import { ComponentType } from "react";

// Types for the agent
export interface UIComponentSpec {
  name: string;
  type: "layout" | "form" | "display" | "navigation" | "feedback";
  props: Record<string, any>;
  children?: UIComponentSpec[];
  styles?: Record<string, any>;
}

export interface PageSpec {
  name: string;
  path: string;
  components: UIComponentSpec[];
  layout?: string;
  auth?: boolean;
}

export interface ThemeSpec {
  palette: {
    primary: {
      main: string;
      light?: string;
      dark?: string;
    };
    secondary: {
      main: string;
      light?: string;
      dark?: string;
    };
    background?: {
      default?: string;
      paper?: string;
    };
    text?: {
      primary?: string;
      secondary?: string;
    };
    mode?: "light" | "dark";
  };
  typography?: Record<string, any>;
  shape?: {
    borderRadius?: number;
  };
  spacing?: number;
}

export interface SaaSUISpec {
  appName: string;
  pages: PageSpec[];
  theme: ThemeSpec;
  routes: RouteSpec[];
  components: Record<string, UIComponentSpec>;
}

export interface RouteSpec {
  path: string;
  component: string;
  auth: boolean;
  exact?: boolean;
}

export interface ComponentLibrarySpec {
  name: string;
  components: Record<string, ComponentType<any>>;
}

// The Frontend UI Agent class
export class FrontendUIAgent {
  private spec: SaaSUISpec;
  private componentLibrary: ComponentLibrarySpec;

  constructor(appName: string, theme?: ThemeSpec) {
    this.spec = {
      appName,
      pages: [],
      theme: theme || this.getDefaultTheme(),
      routes: [],
      components: {},
    };

    this.componentLibrary = {
      name: "MUI",
      components: {},
    };
  }

  // Set the theme for the application
  setTheme(theme: ThemeSpec): FrontendUIAgent {
    this.spec.theme = { ...this.spec.theme, ...theme };
    return this;
  }

  // Get the default theme
  private getDefaultTheme(): ThemeSpec {
    return {
      palette: {
        primary: {
          main: "#1976d2",
          light: "#42a5f5",
          dark: "#1565c0",
        },
        secondary: {
          main: "#dc004e",
          light: "#ff4081",
          dark: "#9a0036",
        },
        background: {
          default: "#f5f5f5",
          paper: "#ffffff",
        },
        text: {
          primary: "rgba(0, 0, 0, 0.87)",
          secondary: "rgba(0, 0, 0, 0.6)",
        },
        mode: "light",
      },
      typography: {
        fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
        fontSize: 14,
        fontWeightLight: 300,
        fontWeightRegular: 400,
        fontWeightMedium: 500,
        fontWeightBold: 700,
      },
      shape: {
        borderRadius: 4,
      },
      spacing: 8,
    };
  }

  // Add a page to the application
  addPage(page: PageSpec): FrontendUIAgent {
    this.spec.pages.push(page);

    // Automatically add a route for this page
    this.spec.routes.push({
      path: page.path,
      component: page.name,
      auth: page.auth || false,
      exact: true,
    });

    return this;
  }

  // Add a component to the library
  addComponent(component: UIComponentSpec): FrontendUIAgent {
    this.spec.components[component.name] = component;
    return this;
  }

  // Generate the application specification
  generateSpec(): SaaSUISpec {
    return this.spec;
  }

  // Generate the theme configuration for MUI
  generateThemeConfig(): ThemeOptions {
    return this.spec.theme as ThemeOptions;
  }

  // Generate a dashboard layout
  generateDashboardLayout(
    sidebarItems: { label: string; path: string; icon?: string }[]
  ): UIComponentSpec {
    return {
      name: "DashboardLayout",
      type: "layout",
      props: {
        sidebarItems,
        appName: this.spec.appName,
      },
      children: [],
      styles: {
        root: {
          display: "flex",
          minHeight: "100vh",
        },
        sidebar: {
          width: 240,
          flexShrink: 0,
        },
        content: {
          flexGrow: 1,
          padding: 3,
        },
      },
    };
  }

  // Generate a data table component
  generateDataTable(
    columns: { field: string; headerName: string; width?: number }[],
    dataKey: string
  ): UIComponentSpec {
    return {
      name: "DataTable",
      type: "display",
      props: {
        columns,
        dataKey,
        pagination: true,
        sorting: true,
        filtering: true,
      },
      styles: {
        root: {
          width: "100%",
          overflowX: "auto",
        },
      },
    };
  }

  // Generate a form component
  generateForm(
    fields: {
      name: string;
      label: string;
      type: "text" | "email" | "password" | "select" | "checkbox" | "date";
      required?: boolean;
      options?: { label: string; value: string }[];
    }[],
    onSubmit: string
  ): UIComponentSpec {
    return {
      name: "Form",
      type: "form",
      props: {
        fields,
        onSubmit,
        validation: true,
      },
      styles: {
        root: {
          width: "100%",
          maxWidth: 500,
          margin: "0 auto",
        },
        field: {
          marginBottom: 2,
        },
        actions: {
          marginTop: 3,
          display: "flex",
          justifyContent: "flex-end",
        },
      },
    };
  }

  // Generate a card component
  generateCard(
    title: string,
    content: UIComponentSpec[],
    actions?: UIComponentSpec[]
  ): UIComponentSpec {
    return {
      name: "Card",
      type: "display",
      props: {
        title,
        elevation: 1,
      },
      children: [
        ...content,
        ...(actions
          ? [
              {
                name: "CardActions",
                type: "display",
                props: {},
                children: actions,
              } as UIComponentSpec,
            ]
          : []),
      ],
      styles: {
        root: {
          marginBottom: 2,
        },
      },
    };
  }

  // Generate a complete SaaS dashboard
  generateSaaSDashboard(): SaaSUISpec {
    // Add common pages
    this.addPage({
      name: "Dashboard",
      path: "/dashboard",
      components: [
        this.generateCard("Overview", [
          {
            name: "Typography",
            type: "display",
            props: {
              variant: "h6",
              children: "Welcome to your dashboard",
            },
          },
        ]),
        this.generateCard("Recent Activity", [
          this.generateDataTable(
            [
              { field: "id", headerName: "ID", width: 70 },
              { field: "action", headerName: "Action", width: 200 },
              { field: "date", headerName: "Date", width: 130 },
            ],
            "activities"
          ),
        ]),
      ],
      layout: "DashboardLayout",
      auth: true,
    });

    this.addPage({
      name: "Login",
      path: "/login",
      components: [
        this.generateForm(
          [
            {
              name: "email",
              label: "Email",
              type: "email",
              required: true,
            },
            {
              name: "password",
              label: "Password",
              type: "password",
              required: true,
            },
          ],
          "handleLogin"
        ),
      ],
      auth: false,
    });

    this.addPage({
      name: "Settings",
      path: "/settings",
      components: [
        this.generateForm(
          [
            {
              name: "name",
              label: "Name",
              type: "text",
              required: true,
            },
            {
              name: "email",
              label: "Email",
              type: "email",
              required: true,
            },
            {
              name: "theme",
              label: "Theme",
              type: "select",
              options: [
                { label: "Light", value: "light" },
                { label: "Dark", value: "dark" },
              ],
            },
          ],
          "handleUpdateSettings"
        ),
      ],
      layout: "DashboardLayout",
      auth: true,
    });

    // Add dashboard layout
    this.addComponent(
      this.generateDashboardLayout([
        { label: "Dashboard", path: "/dashboard", icon: "Dashboard" },
        { label: "Settings", path: "/settings", icon: "Settings" },
        { label: "Logout", path: "/logout", icon: "Logout" },
      ])
    );

    return this.spec;
  }

  // Generate code for the application
  generateCode(): Record<string, string> {
    // This would generate actual React component code
    // For now, we'll return a placeholder
    return {
      "App.tsx": this.generateAppCode(),
      "theme.ts": this.generateThemeCode(),
      // Add more files as needed
    };
  }

  // Generate App.tsx code
  private generateAppCode(): string {
    return `
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { theme } from './theme';
${this.spec.pages.map((page) => `import ${page.name} from './pages/${page.name}';`).join("\n")}

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Routes>
          ${this.spec.routes.map((route) => `<Route path="${route.path}" element={<${route.component} />} />`).join("\n          ")}
        </Routes>
      </Router>
    </ThemeProvider>
  );
}

export default App;
    `;
  }

  // Generate theme.ts code
  private generateThemeCode(): string {
    return `
import { createTheme } from '@mui/material/styles';

export const theme = createTheme(${JSON.stringify(this.spec.theme, null, 2)});
    `;
  }
}

// Example usage
export const createSaaSUI = (
  appName: string,
  theme?: ThemeSpec
): FrontendUIAgent => {
  return new FrontendUIAgent(appName, theme);
};

// Export a function to generate a complete SaaS UI
export const generateCompleteSaaSUI = (
  appName: string,
  primaryColor: string = "#1976d2"
): SaaSUISpec => {
  const agent = new FrontendUIAgent(appName, {
    palette: {
      primary: {
        main: primaryColor,
      },
      secondary: {
        main: "#dc004e",
      },
      mode: "light",
    },
  });

  return agent.generateSaaSDashboard();
};
