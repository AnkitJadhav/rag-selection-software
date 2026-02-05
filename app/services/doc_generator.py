"""
Documentation Generator Service
Generates comprehensive documentation for RAG system recommendations
"""
from typing import List, Dict, Any
from app.schemas.recommendations import (
    ArchitectureDiagram,
    ImplementationStep,
    PerformanceMetrics
)
from app.utils.diagram_generator import DiagramGenerator
from app.data.rag_profiles import get_rag_system


class DocumentationGenerator:
    """Generates documentation for RAG system recommendations"""
    
    def __init__(self):
        self.diagram_generator = DiagramGenerator()
    
    def generate_architecture_diagram(self, rag_system_id: str) -> ArchitectureDiagram:
        """Generate architecture diagram for a RAG system"""
        diagram_code = self.diagram_generator.generate_diagram(rag_system_id)
        profile = get_rag_system(rag_system_id)
        
        return ArchitectureDiagram(
            type="mermaid",
            diagram=diagram_code,
            description=f"Architecture diagram for {profile['name']} showing the flow from user query to response"
        )
    
    def generate_implementation_roadmap(self, rag_system_id: str) -> List[ImplementationStep]:
        """Generate step-by-step implementation roadmap"""
        profile = get_rag_system(rag_system_id)
        complexity = profile.get("complexity", "medium")
        
        base_steps = [
            ImplementationStep(
                step_number=1,
                title="Environment Setup",
                description="Install dependencies, set up virtual environment, configure API keys",
                estimated_time="30 minutes",
                dependencies=[]
            ),
            ImplementationStep(
                step_number=2,
                title="Data Preparation",
                description="Load and preprocess documents, implement chunking strategy",
                estimated_time="1-2 hours",
                dependencies=["Environment Setup"]
            ),
            ImplementationStep(
                step_number=3,
                title="Vector Store Setup",
                description="Initialize vector database, create embeddings, store documents",
                estimated_time="1-2 hours",
                dependencies=["Data Preparation"]
            ),
            ImplementationStep(
                step_number=4,
                title="Retrieval Implementation",
                description="Implement retrieval logic, configure search parameters",
                estimated_time="1-2 hours",
                dependencies=["Vector Store Setup"]
            ),
            ImplementationStep(
                step_number=5,
                title="LLM Integration",
                description="Configure OpenRouter API, implement generation logic",
                estimated_time="1 hour",
                dependencies=["Retrieval Implementation"]
            ),
            ImplementationStep(
                step_number=6,
                title="Testing & Evaluation",
                description="Test with sample queries, evaluate performance, iterate",
                estimated_time="2-4 hours",
                dependencies=["LLM Integration"]
            )
        ]
        
        # Add system-specific steps
        if rag_system_id == "advanced_rag":
            base_steps.insert(4, ImplementationStep(
                step_number=4,
                title="Reranking Setup",
                description="Implement reranking component, configure compression",
                estimated_time="2-3 hours",
                dependencies=["Retrieval Implementation"]
            ))
            # Renumber subsequent steps
            for i in range(5, len(base_steps)):
                base_steps[i].step_number = i + 1
        
        elif rag_system_id == "self_rag":
            base_steps.insert(5, ImplementationStep(
                step_number=5,
                title="Self-Reflection Logic",
                description="Implement reflection mechanism, quality assessment",
                estimated_time="3-4 hours",
                dependencies=["LLM Integration"]
            ))
            for i in range(6, len(base_steps)):
                base_steps[i].step_number = i + 1
        
        elif rag_system_id == "adaptive_rag":
            base_steps.insert(3, ImplementationStep(
                step_number=3,
                title="Query Classifier",
                description="Implement query complexity classification",
                estimated_time="2-3 hours",
                dependencies=["Data Preparation"]
            ))
            for i in range(4, len(base_steps)):
                base_steps[i].step_number = i + 1
        
        elif rag_system_id == "graph_rag":
            base_steps.insert(2, ImplementationStep(
                step_number=2,
                title="Knowledge Graph Construction",
                description="Extract entities, build relationships, create graph structure",
                estimated_time="4-6 hours",
                dependencies=["Data Preparation"]
            ))
            for i in range(3, len(base_steps)):
                base_steps[i].step_number = i + 1
        
        # Adjust time estimates based on complexity
        if complexity == "high" or complexity == "very_high":
            for step in base_steps:
                if "hour" in step.estimated_time:
                    hours = int(step.estimated_time.split()[0].split("-")[0])
                    step.estimated_time = f"{hours * 2}-{hours * 3} hours"
        
        return base_steps
    
    def generate_performance_metrics(self, rag_system_id: str) -> PerformanceMetrics:
        """Generate performance metrics for a RAG system"""
        profile = get_rag_system(rag_system_id)
        latency = profile.get("latency", "near_real_time")
        accuracy = profile.get("accuracy", "medium")
        scalability = profile.get("scalability", "medium")
        
        latency_map = {
            "real_time": "< 1 second",
            "near_real_time": "1-5 seconds",
            "batch": "5-30 seconds",
            "flexible": "Variable"
        }
        
        accuracy_map = {
            "low": "Basic accuracy, suitable for simple queries",
            "medium": "Good accuracy for most use cases",
            "high": "High accuracy with proper configuration",
            "very_high": "Very high accuracy with self-correction"
        }
        
        scalability_map = {
            "low": "Suitable for small datasets (< 1GB)",
            "medium": "Handles medium datasets (1-100GB)",
            "high": "Scales to large datasets (100GB+)"
        }
        
        resource_usage = "Low" if profile.get("complexity") == "low" else "Medium" if profile.get("complexity") == "medium" else "High"
        
        return PerformanceMetrics(
            expected_latency=latency_map.get(latency, "1-5 seconds"),
            accuracy_level=accuracy_map.get(accuracy, "Good accuracy"),
            resource_usage=resource_usage,
            scalability=scalability_map.get(scalability, "Medium scalability")
        )
    
    def generate_integration_guide(self, rag_system_id: str) -> str:
        """Generate integration guide"""
        profile = get_rag_system(rag_system_id)
        
        guide = f"""# Integration Guide for {profile['name']}

## Overview
{profile['description']}

## Prerequisites
- Python 3.10+
- OpenRouter API key
- Vector database (ChromaDB, Pinecone, etc.)
- Document corpus

## Integration Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Set up your `.env` file with:
- OPENROUTER_API_KEY
- OPENROUTER_MODEL
- Vector database credentials

### 3. Initialize Components
- Set up vector store
- Configure embedding model
- Initialize LLM client with OpenRouter

### 4. Load and Process Data
- Load your documents
- Apply appropriate chunking strategy
- Generate embeddings
- Store in vector database

### 5. Implement Retrieval
- Configure retrieval parameters
- Implement search logic
- Add any system-specific components (reranking, reflection, etc.)

### 6. Deploy
- Set up API endpoints
- Configure monitoring
- Implement error handling

## Best Practices
- Start with a small dataset for testing
- Monitor API usage and costs
- Implement caching for frequent queries
- Set up logging and monitoring
- Test with diverse query types

## Common Issues
- **High latency**: Consider caching or optimizing retrieval
- **Low accuracy**: Adjust chunk size, add reranking, or use more context
- **API rate limits**: Implement retry logic and rate limiting
"""
        
        return guide
    
    def generate_testing_strategy(self, rag_system_id: str) -> str:
        """Generate testing strategy"""
        return f"""# Testing Strategy for {rag_system_id}

## Unit Tests
- Test document loading and chunking
- Test embedding generation
- Test retrieval logic
- Test LLM integration

## Integration Tests
- End-to-end query processing
- Vector store operations
- API endpoint testing
- Error handling

## Evaluation Metrics
- Retrieval accuracy (precision, recall)
- Response quality (BLEU, ROUGE, semantic similarity)
- Latency measurements
- Cost analysis

## Test Data
- Create diverse query sets
- Include edge cases
- Test with different document types
- Validate with domain experts

## Continuous Testing
- Set up automated test suite
- Monitor performance over time
- A/B test different configurations
- Collect user feedback
"""
