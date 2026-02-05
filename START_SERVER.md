# How to Start the Server

## Quick Start

1. **Open a terminal/PowerShell in the project directory:**
   ```
   cd "C:\Users\ASUS\Documents\RAG selection Software"
   ```

2. **Start the server using one of these methods:**

   **Method 1: Using the run script**
   ```bash
   python run.py
   ```

   **Method 2: Using uvicorn directly**
   ```bash
   python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```

3. **Wait for the server to start** - You should see:
   ```
   INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
   INFO:     Started reloader process
   INFO:     Started server process
   INFO:     Application startup complete.
   ```

4. **Access the API:**
   - **Interactive API Docs**: http://127.0.0.1:8000/docs
   - **Alternative Docs**: http://127.0.0.1:8000/redoc
   - **Health Check**: http://127.0.0.1:8000/health
   - **API Root**: http://127.0.0.1:8000/

## Testing the API

### Using the Swagger UI (Easiest):
1. Open http://127.0.0.1:8000/docs in your browser
2. Click on `POST /api/v1/recommend`
3. Click "Try it out"
4. Paste this example JSON:
```json
{
  "data_type": "text",
  "data_volume": "medium",
  "use_case": "question_answering",
  "latency_requirement": "near_real_time",
  "accuracy_priority": "high",
  "budget": "open_source"
}
```
5. Click "Execute"

### Using PowerShell:
```powershell
$body = @{
    data_type = "text"
    data_volume = "medium"
    use_case = "question_answering"
    latency_requirement = "near_real_time"
    accuracy_priority = "high"
    budget = "open_source"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/recommend" -Method Post -Body $body -ContentType "application/json"
```

## Troubleshooting

If you get import errors:
- Make sure you're in the project root directory
- Verify dependencies are installed: `pip install -r requirements.txt`

If port 8000 is in use:
- Use a different port: `--port 8001`

If the server doesn't start:
- Check for error messages in the terminal
- Make sure Python 3.10+ is installed
- Verify all dependencies from requirements.txt are installed
