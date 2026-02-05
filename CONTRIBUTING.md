# Contributing to RAG System Recommender

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/rag-selection-software.git`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Commit: `git commit -m "Add your feature"`
6. Push: `git push origin feature/your-feature-name`
7. Open a Pull Request

## Development Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file (copy from `.env.example`):
   ```bash
   cp .env.example .env
   # Add your OPENROUTER_API_KEY
   ```

3. Run the server:
   ```bash
   python run.py
   ```

## Code Style

- Follow PEP 8 for Python code
- Use type hints where possible
- Add docstrings to functions and classes
- Keep functions focused and small

## Adding New RAG Systems

To add a new RAG system:

1. Edit `app/data/rag_profiles.py`
2. Add a new entry to `RAG_PROFILES` dictionary
3. Include:
   - `unique_capabilities`: List of unique features
   - `unique_identifiers`: Dictionary of distinguishing characteristics
   - All standard fields (description, pros, cons, etc.)

## Testing

Run tests with:
```bash
pytest
```

## Pull Request Guidelines

- Provide a clear description of changes
- Reference any related issues
- Ensure tests pass
- Update documentation if needed

## Questions?

Open an issue for questions or discussions!
