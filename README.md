# RAG System Recommendation API

An intelligent FastAPI-based system that analyzes user requirements and recommends the optimal RAG (Retrieval-Augmented Generation) architecture with comprehensive explanations, sample code, and implementation guides.

## Features

- **Beautiful Web UI**: User-friendly interface for easy interaction
- **Intelligent Recommendation Engine**: Analyzes user requirements and recommends the best RAG system
- **Multiple RAG Architectures**: Supports 20+ different RAG system types including all 16 standard classifications
- **Code Generation**: Generates complete, framework-specific code templates
- **Comprehensive Documentation**: Includes architecture diagrams, implementation roadmaps, and comparisons
- **OpenRouter Integration**: Uses OpenRouter API for flexible LLM model selection
- **Interactive Results**: View recommendations with tabs for details, code, and roadmap

## Quick Start

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Configure Environment** (Optional - for advanced features)
Create a `.env` file in the project root with:
```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-4-turbo-preview
```

You can get your OpenRouter API key from https://openrouter.ai/

3. **Run the Server**
```bash
python run.py
```
Or:
```bash
uvicorn app.main:app --reload
```

4. **Access the Application**
- **Web UI (Recommended)**: http://localhost:8000/ or http://127.0.0.1:8000/
- **API Documentation (Swagger)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc

## API Endpoints

- `POST /recommend` - Get RAG system recommendations based on requirements
- `GET /rag-systems` - List all available RAG systems
- `GET /rag-systems/{id}` - Get detailed info about a specific RAG system
- `POST /compare` - Compare multiple RAG systems side-by-side
- `GET /frameworks` - List supported frameworks

## Example Request

```bash
curl -X POST "http://localhost:8000/recommend" \
  -H "Content-Type: application/json" \
  -d '{
    "data_type": "text",
    "data_volume": "medium",
    "use_case": "question_answering",
    "latency_requirement": "near_real_time",
    "accuracy_priority": "high",
    "budget": "open_source"
  }'
```

## Project Structure

```
rag-selection-software/
├── app/
│   ├── main.py              # FastAPI application
│   ├── api/                 # API routes
│   ├── schemas/             # Pydantic models
│   ├── services/            # Business logic
│   ├── data/                # RAG profiles and templates
│   └── utils/               # Utility functions
├── config/                  # Configuration (LLM clients)
└── tests/                   # Test files
```

## Supported RAG Systems

### Core 16 Standard Types (from classification):
1. **Standard RAG** - Basic retrieval and generation integration
2. **Agentic RAG** - Autonomous agents with tool use
3. **Graph RAG** - Knowledge graphs and relational reasoning
4. **Modular RAG** - Independent, composable modules
5. **Memory-Augmented RAG** - External memory storage and retrieval
6. **Multi-Modal RAG** - Cross-modal retrieval (text, images, audio)
7. **Federated RAG** - Decentralized, privacy-preserving
8. **Streaming RAG** - Real-time data retrieval and generation
9. **ODQA RAG** - Open-Domain Question Answering
10. **Contextual Retrieval RAG** - Context-aware with conversation history
11. **Knowledge-Enhanced RAG** - Structured knowledge base integration
12. **Domain-Specific RAG** - Industry/field-specific customization
13. **Hybrid RAG** - Multiple retrieval strategies combined
14. **Self-RAG** - Self-reflection and iterative refinement
15. **HyDE RAG** - Hypothetical Document Embeddings
16. **Recursive/Multi-Step RAG** - Multiple rounds of retrieval and generation

### Additional Advanced Types:
- **Advanced RAG** - Enhanced with reranking and query expansion
- **Corrective RAG** - Error detection and correction
- **Adaptive RAG** - Dynamic routing based on query complexity
- **Parent-Child RAG** - Hierarchical document chunks
- **Sentence Window RAG** - Context-aware sentence-level retrieval

## Features in Detail

### Chat Interface
- **Natural Language Input**: Answer questions naturally - the system understands various formats
- **Smart Inference**: Automatically makes decisions when input is unclear
- **Example Suggestions**: Provides helpful examples when clarification is needed
- **Multi-Select Support**: Select multiple options for requirements

### AI-Powered Matching
- **Semantic Understanding**: Uses AI to understand nuanced requirements
- **Unique Capability Matching**: Matches requirements to RAG systems based on unique characteristics
- **Hybrid Scoring**: Combines rule-based and AI semantic matching for accuracy

### Detailed Explanations
- **"Tell me more" Feature**: Get AI-powered detailed explanations of any RAG system
- **Comprehensive Coverage**: Explains architecture, use cases, pros/cons, and implementation
- **Practical Insights**: Real-world examples and actionable advice

## Requirements

- Python 3.8+
- FastAPI
- See `requirements.txt` for full dependencies

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT
