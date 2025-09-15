# Contributing to EtoAudioBook

Thank you for your interest in contributing to EtoAudioBook! This document provides guidelines and information for contributors.

## Development Setup

### Prerequisites
- Node.js (v18 or higher) - required for React 19
- Python 3.8 or higher
- Git
- TypeScript knowledge recommended

### Backend Setup
1. Navigate to the Backend directory:
   ```bash
   cd Backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Install development dependencies:
   ```bash
   pip install black flake8 pytest pytest-cov mypy
   ```

### Frontend Setup
1. Navigate to the Frontend directory:
   ```bash
   cd Frontend
   ```

2. Initialize React 19 + TypeScript project:
   ```bash
   # Using Vite (recommended)
   npm create vite@latest . -- --template react-ts
   # OR using Create React App
   npx create-react-app . --template typescript
   ```

3. Install MUI and additional dependencies:
   ```bash
   npm install @mui/material @emotion/react @emotion/styled
   npm install @mui/icons-material
   npm install react-router@7
   npm install axios
   ```

4. Install development dependencies:
   ```bash
   npm install --save-dev eslint prettier @types/node
   ```

## Code Style Guidelines

### Python (Backend)
- Follow PEP 8 style guide
- Use Black for code formatting (line length: 88)
- Use flake8 for linting
- Use type hints where appropriate
- Write docstrings for functions and classes

### TypeScript/React (Frontend)
- Use ESLint with TypeScript configuration
- Use Prettier for code formatting
- Follow React 19 + TypeScript best practices
- Use functional components with hooks and proper TypeScript interfaces
- Integrate MUI components with CSS Modules for styling
- Write meaningful component and variable names with proper typing

## Development Workflow

### Before Making Changes
1. Create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make sure all tools are working:
   ```bash
   # Backend
   cd Backend
   black --check .
   flake8 .
   pytest

   # Frontend
   cd Frontend
   npm run lint
   npm run type-check  # TypeScript checking
   npm test
   ```

### Making Changes
1. Write your code following the style guidelines
2. Add tests for new functionality
3. Update documentation if needed
4. Run the linters and tests:
   ```bash
   # Backend
   black .
   flake8 .
   pytest

   # Frontend
   npm run lint:fix
   npm run type-check
   npm test
   ```

### Submitting Changes
1. Commit your changes with a clear message:
   ```bash
   git add .
   git commit -m "feat: add voice preview functionality"
   ```

2. Push your branch:
   ```bash
   git push origin feature/your-feature-name
   ```

3. Create a pull request with:
   - Clear description of changes
   - Screenshots if UI changes
   - Test results

## Code Quality Tools

### Automated Formatting
- **Backend**: Black formatter (88 character line length)
- **Frontend**: Prettier with ESLint integration

### Linting
- **Backend**: flake8 with custom configuration
- **Frontend**: ESLint with React-specific rules

### Testing
- **Backend**: pytest with coverage reporting
- **Frontend**: Jest with React Testing Library

## Project Structure

```
EtoAudioBook-App/
├── Backend/                 # Flask API server
│   ├── app.py              # Main application
│   ├── requirements.txt    # Python dependencies
│   ├── .flake8            # Linting configuration
│   └── pyproject.toml     # Python project configuration
├── Frontend/               # React application
│   ├── src/               # Source code
│   ├── public/            # Static assets
│   ├── package.json       # Node dependencies
│   └── .eslintrc.js       # ESLint configuration
├── .vscode/               # VS Code settings
├── .editorconfig          # Editor configuration
├── .prettierrc            # Prettier configuration
└── .gitignore            # Git ignore rules
```

## Common Commands

### Backend
```bash
# Format code
black .

# Lint code
flake8 .

# Run tests
pytest

# Run tests with coverage
pytest --cov=. --cov-report=html

# Start development server
python app.py
```

### Frontend
```bash
# Start development server
npm run dev        # Vite
# OR
npm start          # Create React App

# Run tests
npm test

# TypeScript type checking
npm run type-check

# Lint code
npm run lint

# Fix linting issues
npm run lint:fix

# Build for production
npm run build
```

## Troubleshooting

### Common Issues
1. **Import errors**: Make sure virtual environment is activated
2. **Linting failures**: Run formatters before committing
3. **Test failures**: Check that all dependencies are installed

### Getting Help
- Check existing issues on GitHub
- Review the documentation
- Ask questions in pull request discussions

## License
By contributing to EtoAudioBook, you agree that your contributions will be licensed under the same license as the project.
