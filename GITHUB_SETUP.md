# GitHub Setup Instructions

## Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `rag-selection-software` (or your preferred name)
3. Description: "Intelligent RAG System Recommendation Engine with AI-Powered Matching"
4. Choose Public or Private
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

## Step 2: Push Your Code

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add the remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/rag-selection-software.git

# Rename branch to main (if needed)
git branch -M main

# Push your code
git push -u origin main
```

## Step 3: Verify

1. Go to your repository on GitHub
2. Check that all files are there
3. Verify `.env` is NOT in the repository (it should be in .gitignore)

## Important Notes

✅ **DO commit:**
- All source code files
- README.md
- requirements.txt
- .gitignore
- .env.example (template file)

❌ **DO NOT commit:**
- .env (contains your API key)
- __pycache__/ folders
- .pyc files

## Optional: Add Topics/Tags

On GitHub, click "Add topics" and add:
- `rag`
- `retrieval-augmented-generation`
- `fastapi`
- `ai`
- `machine-learning`
- `llm`
- `openrouter`

## Optional: Add a License

If you want to add a license file:
1. Go to your repository
2. Click "Add file" → "Create new file"
3. Name it `LICENSE`
4. Choose a license (MIT is recommended)
5. Commit

## Troubleshooting

If you get authentication errors:
- Use GitHub CLI: `gh auth login`
- Or use a Personal Access Token instead of password
