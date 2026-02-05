# API Key Setup Guide

## Problem
You're seeing "Not Found" error when trying to use "Tell me more about this RAG" feature.

## Solution
The feature requires an OpenRouter API key to generate AI-powered explanations.

## Steps to Fix

1. **Get your OpenRouter API Key**
   - Go to https://openrouter.ai/
   - Sign up or log in
   - Navigate to your API keys section
   - Create a new API key

2. **Add to .env file**
   - Open the `.env` file in the project root
   - Add this line (replace `your_key_here` with your actual key):
   ```
   OPENROUTER_API_KEY=your_key_here
   OPENROUTER_MODEL=openai/gpt-4-turbo-preview
   ```

3. **Restart the server**
   - Stop the current server (Ctrl+C)
   - Start it again: `python run.py`

## Example .env file
```
OPENROUTER_API_KEY=sk-or-v1-abc123def456...
OPENROUTER_MODEL=openai/gpt-4-turbo-preview
```

## Verify Setup
After adding the key, the "Tell me more about this RAG" feature should work.

## Note
- The API key is only needed for the AI explanation feature
- Basic recommendations work without the API key
- OpenRouter offers free credits to get started
