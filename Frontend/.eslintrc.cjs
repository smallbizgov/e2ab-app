// Minimal ESLint config to enable linting without warnings by default
/** @type {import('eslint').Linter.Config} */
module.exports = {
  root: true,
  env: { browser: true, es2022: true, node: true },
  parserOptions: {
    ecmaVersion: "latest",
    sourceType: "module",
    ecmaFeatures: { jsx: true },
  },
  ignorePatterns: ["dist/", "node_modules/"],
  overrides: [
    {
      files: ["**/*.ts", "**/*.tsx"],
      parser: "@typescript-eslint/parser",
      parserOptions: {
        project: false,
        tsconfigRootDir: __dirname,
        ecmaFeatures: { jsx: true },
      },
      plugins: ["@typescript-eslint", "react-hooks"],
      rules: {
        // Keep rules minimal to avoid failing CI while config is introduced
      },
    },
  ],
};
