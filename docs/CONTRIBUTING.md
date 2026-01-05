# Contributing Guide

## Development Workflow

### 1. Setting Up Development Environment
```bash
# Clone the repository
git clone <repository-url>
cd "Distributed Book Recommender"

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Making Changes

1. Create a new branch for your feature
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes
3. Test your changes
4. Commit with descriptive messages
   ```bash
   git commit -m "feat: add new feature description"
   ```

### 3. Commit Message Format

Follow conventional commit format:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance tasks

### 4. Testing

Before submitting:
- Run all notebooks to ensure they work
- Test the Gradio dashboard
- Verify API integrations

### 5. Submitting Changes

1. Push your branch
2. Create a Pull Request
3. Wait for review

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and small

## Debugging Tips

- Check API keys in `.env` file
- Verify ChromaDB connection
- Test embeddings generation
- Check data file paths

