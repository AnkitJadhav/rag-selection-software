# Quick Start Guide

## Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

## Step-by-Step Setup

### 1. Install Python Dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

Or if you prefer using a virtual environment (recommended):

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root directory with your OpenRouter API credentials:

**Windows (PowerShell):**
```powershell
@"
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-4-turbo-preview
"@ | Out-File -FilePath .env -Encoding utf8
```

**Windows (CMD) or Linux/Mac:**
```bash
echo OPENROUTER_API_KEY=your_openrouter_api_key_here > .env
echo OPENROUTER_MODEL=openai/gpt-4-turbo-preview >> .env
```

**Or manually create `.env` file:**
```
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-4-turbo-preview
```

**Get your OpenRouter API key:**
1. Go to https://openrouter.ai/
2. Sign up or log in
3. Navigate to Keys section
4. Create a new API key
5. Copy and paste it into your `.env` file

### 3. Run the Application

**Option A: Using the run script (easiest)**
```bash
python run.py
```

**Option B: Using uvicorn directly**
```bash
uvicorn app.main:app --reload
```

**Option C: Using uvicorn with custom host/port**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 4. Access the API

Once running, you'll see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Access the API:**
- **Interactive API Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc
- **API Root**: http://localhost:8000/
- **Health Check**: http://localhost:8000/health

### 5. Test the API

**Using the Swagger UI (easiest):**
1. Go to http://localhost:8000/docs
2. Click on `POST /api/v1/recommend`
3. Click "Try it out"
4. Enter your requirements in JSON format
5. Click "Execute"

**Example JSON for testing:**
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

**Using curl (command line):**
```bash
curl -X POST "http://localhost:8000/api/v1/recommend" \
  -H "Content-Type: application/json" \
  -d "{\"data_type\": \"text\", \"data_volume\": \"medium\", \"use_case\": \"question_answering\", \"latency_requirement\": \"near_real_time\", \"accuracy_priority\": \"high\", \"budget\": \"open_source\"}"
```

**Using PowerShell:**
```powershell
$body = @{
    data_type = "text"
    data_volume = "medium"
    use_case = "question_answering"
    latency_requirement = "near_real_time"
    accuracy_priority = "high"
    budget = "open_source"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/v1/recommend" -Method Post -Body $body -ContentType "application/json"
```

## Available Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `POST /api/v1/recommend` - Get RAG system recommendations
- `GET /api/v1/rag-systems` - List all RAG systems
- `GET /api/v1/rag-systems/{id}` - Get specific RAG system details
- `POST /api/v1/compare` - Compare multiple RAG systems
- `GET /api/v1/frameworks` - List supported frameworks

## Troubleshooting

### Issue: "Module not found" errors
**Solution:** Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "OPENROUTER_API_KEY not found"
**Solution:** 
1. Make sure you created a `.env` file in the project root
2. Check that the file is named exactly `.env` (not `.env.txt`)
3. Verify the API key is correct

### Issue: Port 8000 already in use
**Solution:** Use a different port:
```bash
uvicorn app.main:app --port 8001 --reload
```

### Issue: Import errors
**Solution:** Make sure you're running from the project root directory and Python can find the `app` module.

## Stopping the Server

Press `CTRL+C` in the terminal where the server is running.
