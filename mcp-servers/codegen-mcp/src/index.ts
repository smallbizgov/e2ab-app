#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// Create an MCP server
const server = new McpServer({
  name: "codegen-server",
  version: "0.1.0",
});

// Add a tool for generating code
server.tool(
  "generate_function",
  {
    language: z
      .string()
      .describe("Programming language (e.g., python, javascript, typescript)"),
    description: z.string().describe("Description of the function to generate"),
  },
  async ({ language, description }) => {
    try {
      // Simple code generation based on language
      let code = "";
      if (language.toLowerCase() === "python") {
        code = `def ${description.replace(/\s+/g, "_")}():\n    """${description}"""\n    print("Hello, World!")`;
      } else if (language.toLowerCase() === "javascript") {
        code = `function ${description.replace(/\s+/g, "")}() {\n    // ${description}\n    console.log("Hello, World!");\n}`;
      } else if (language.toLowerCase() === "typescript") {
        code = `function ${description.replace(/\s+/g, "")}(): void {\n    // ${description}\n    console.log("Hello, World!");\n}`;
      } else {
        code = `// Generated code for ${language}\n// ${description}\nconsole.log("Hello, World!");`;
      }

      return {
        content: [
          {
            type: "text",
            text: code,
          },
        ],
      };
    } catch (error) {
      return {
        content: [
          {
            type: "text",
            text: `Error generating code: ${error instanceof Error ? error.message : "Unknown error"}`,
          },
        ],
        isError: true,
      };
    }
  }
);

// Start receiving messages on stdin and sending messages on stdout
const transport = new StdioServerTransport();
await server.connect(transport);
console.error("Codegen MCP server running on stdio");
