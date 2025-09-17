// Test script to verify Context7 MCP server
const { spawn } = require("child_process");

const server = spawn(
  `"C:\\Program Files\\nodejs\\npm.cmd"`,
  ["exec", "@upstash/context7-mcp"],
  {
    stdio: ["pipe", "pipe", "pipe"],
    env: { ...process.env, DEFAULT_MINIMUM_TOKENS: "" },
    shell: true,
  }
);

server.stdout.on("data", (data) => {
  console.log("Server output:", data.toString());
});

server.stderr.on("data", (data) => {
  console.error("Server error:", data.toString());
});

server.on("close", (code) => {
  console.log(`Server exited with code ${code}`);
});

// Send initialization message
const initMessage = {
  jsonrpc: "2.0",
  id: 1,
  method: "initialize",
  params: {
    protocolVersion: "2024-11-05",
    capabilities: {},
    clientInfo: {
      name: "test-client",
      version: "1.0.0",
    },
  },
};

server.stdin.write(JSON.stringify(initMessage) + "\n");

setTimeout(() => {
  server.kill();
}, 5000);
