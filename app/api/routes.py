"""
API Routes for RAG System Recommendation
"""
from fastapi import APIRouter, HTTPException, Body
from typing import List, Optional
from pydantic import BaseModel
from app.schemas.requirements import UserRequirements
from app.schemas.recommendations import (
    RecommendationResponse,
    RAGRecommendation,
    ComparisonMatrix,
    RAGSystemDetail,
    CodeTemplate,
    ArchitectureDiagram,
    ImplementationStep,
    PerformanceMetrics
)
from app.services.recommender import RAGRecommender
from app.services.code_generator import CodeGenerator
from app.services.doc_generator import DocumentationGenerator
from app.data.rag_profiles import get_all_rag_systems, get_rag_system

router = APIRouter()

# Initialize services
recommender = RAGRecommender()
code_generator = CodeGenerator()
doc_generator = DocumentationGenerator()


@router.post("/recommend", response_model=RecommendationResponse)
async def recommend_rag_system(requirements: UserRequirements):
    """
    Get RAG system recommendations based on user requirements
    """
    try:
        # Get top recommendations with diversity
        top_recommendations = recommender.get_top_recommendations(requirements, top_n=5, ensure_diversity=True)
        
        # Build recommendation objects
        rag_recommendations = []
        for rag_id, score, explanation in top_recommendations:
            profile = get_rag_system(rag_id)
            
            # Generate code templates
            code_templates = code_generator.generate_code_templates(rag_id)
            
            # Generate architecture diagram
            arch_diagram = doc_generator.generate_architecture_diagram(rag_id)
            
            # Generate implementation roadmap
            roadmap = doc_generator.generate_implementation_roadmap(rag_id)
            
            # Generate performance metrics
            perf_metrics = doc_generator.generate_performance_metrics(rag_id)
            
            # Generate integration guide
            integration_guide = doc_generator.generate_integration_guide(rag_id)
            
            # Generate testing strategy
            testing_strategy = doc_generator.generate_testing_strategy(rag_id)
            
            # Estimate cost (simplified)
            cost_estimation = _estimate_cost(profile, requirements)
            
            rag_recommendation = RAGRecommendation(
                rag_system_id=rag_id,
                rag_system_name=profile["name"],
                confidence_score=score,
                explanation=f"{profile['description']}. This system scored {score:.2%} based on your requirements.",
                why_recommended=explanation.get("why_recommended", []),
                why_not_recommended=explanation.get("why_not_recommended"),
                code_templates=code_templates,
                architecture_diagram=arch_diagram,
                implementation_roadmap=roadmap,
                performance_metrics=perf_metrics,
                integration_guide=integration_guide,
                testing_strategy=testing_strategy,
                cost_estimation=cost_estimation
            )
            rag_recommendations.append(rag_recommendation)
        
        # Generate comparison matrix
        comparison_matrix = _generate_comparison_matrix([r.rag_system_id for r in rag_recommendations])
        
        # Check for follow-up questions
        follow_up_questions = _generate_follow_up_questions(requirements)
        
        return RecommendationResponse(
            top_recommendations=rag_recommendations,
            comparison_matrix=comparison_matrix,
            follow_up_questions=follow_up_questions if follow_up_questions else None,
            alternative_considerations=_get_alternative_considerations(requirements)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendations: {str(e)}")


@router.get("/rag-systems", response_model=List[dict])
async def list_rag_systems():
    """
    List all available RAG systems
    """
    systems = get_all_rag_systems()
    return [
        {
            "id": s["id"],
            "name": s["name"],
            "description": s["description"],
            "complexity": s["complexity"]
        }
        for s in systems
    ]


@router.get("/rag-systems/{rag_id}", response_model=RAGSystemDetail)
async def get_rag_system_detail(rag_id: str):
    """
    Get detailed information about a specific RAG system
    """
    try:
        profile = get_rag_system(rag_id)
        
        # Get example code
        code_templates = code_generator.generate_code_templates(rag_id, frameworks=["langchain"])
        example_code = code_templates[0].code if code_templates else None
        
        return RAGSystemDetail(
            id=profile["id"],
            name=profile["name"],
            full_description=profile["description"],
            architecture_overview=_get_architecture_overview(rag_id),
            key_components=_get_key_components(rag_id),
            use_cases=profile.get("use_cases", []),
            when_to_use=profile.get("when_to_use", []),
            when_not_to_use=profile.get("when_not_to_use", []),
            complexity=profile.get("complexity", "medium"),
            framework_support=profile.get("framework_support", []),
            performance_characteristics={
                "latency": profile.get("latency", "near_real_time"),
                "accuracy": profile.get("accuracy", "medium"),
                "scalability": profile.get("scalability", "medium")
            },
            example_code=example_code
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/compare", response_model=ComparisonMatrix)
async def compare_rag_systems(rag_ids: List[str]):
    """
    Compare multiple RAG systems side-by-side
    """
    try:
        systems = [get_rag_system(rid) for rid in rag_ids]
        return _generate_comparison_matrix(rag_ids)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/frameworks", response_model=List[dict])
async def list_frameworks():
    """
    List supported frameworks
    """
    return [
        {
            "name": "langchain",
            "description": "LangChain - Popular framework for building LLM applications",
            "language": "python"
        },
        {
            "name": "llamaindex",
            "description": "LlamaIndex - Data framework for LLM applications",
            "language": "python"
        },
        {
            "name": "haystack",
            "description": "Haystack - End-to-end NLP framework",
            "language": "python"
        },
        {
            "name": "vanilla",
            "description": "Vanilla Python - Custom implementation without frameworks",
            "language": "python"
        }
    ]


class ExplainRAGRequest(BaseModel):
    rag_id: str
    question: Optional[str] = None


@router.post("/explain-rag")
async def explain_rag_system(request: ExplainRAGRequest):
    """
    Get AI-powered detailed explanation of a RAG system
    """
    try:
        from config.llm_config import get_llm_client
        
        rag_id = request.rag_id
        question = request.question
        
        profile = get_rag_system(rag_id)
        
        # Check API key before attempting to use LLM
        try:
            llm_client = get_llm_client()
        except ValueError as ve:
            if "OPENROUTER_API_KEY" in str(ve) or "required" in str(ve).lower():
                raise HTTPException(
                    status_code=400,
                    detail="OPENROUTER_API_KEY is not configured. Please set it in your .env file. Get your key from https://openrouter.ai/"
                )
            raise
        
        # Build comprehensive RAG description
        rag_info = f"""
RAG System: {profile['name']}
Description: {profile['description']}
Complexity: {profile.get('complexity', 'medium')}
Best For: {', '.join(profile.get('best_for', []))}
Pros: {', '.join(profile.get('pros', []))}
Cons: {', '.join(profile.get('cons', []))}
Use Cases: {', '.join(profile.get('use_cases', []))}
Latency: {profile.get('latency', 'near_real_time')}
Accuracy: {profile.get('accuracy', 'medium')}
Scalability: {profile.get('scalability', 'medium')}
When to Use: {', '.join(profile.get('when_to_use', []))}
When NOT to Use: {', '.join(profile.get('when_not_to_use', []))}
"""
        
        if profile.get('unique_capabilities'):
            rag_info += f"\nUnique Capabilities: {', '.join(profile['unique_capabilities'])}"
        
        if profile.get('unique_identifiers'):
            unique_ids = profile['unique_identifiers']
            rag_info += f"\nUnique Identifiers: {', '.join([f'{k}={v}' for k, v in unique_ids.items()])}"
        
        # Create prompt
        if question:
            prompt = f"""User is asking about this RAG system: "{question}"

{rag_info}

Provide a detailed, comprehensive explanation that:
1. Directly answers the user's question
2. Explains how this RAG system works
3. Describes its unique characteristics and advantages
4. Explains when and why to use it
5. Provides practical insights

Be thorough, technical but accessible, and helpful."""
        else:
            prompt = f"""Provide a comprehensive, detailed explanation of this RAG system:

{rag_info}

Your explanation should cover:
1. What this RAG system is and how it works
2. Its unique characteristics and what makes it different from other RAG systems
3. Detailed architecture and workflow
4. When to use it and when not to use it
5. Practical implementation considerations
6. Real-world use cases and examples

Be thorough, technical but accessible, and provide actionable insights."""
        
        explanation = llm_client.generate(prompt, system_prompt="You are an expert in RAG (Retrieval-Augmented Generation) systems. Provide clear, detailed, and helpful explanations.")
        
        return {
            "rag_id": rag_id,
            "rag_name": profile['name'],
            "explanation": explanation,
            "question": question
        }
    except ValueError as e:
        error_msg = str(e)
        # Check if it's an API key error
        if "OPENROUTER_API_KEY" in error_msg or "API key" in error_msg or "required" in error_msg.lower():
            raise HTTPException(
                status_code=400, 
                detail=f"API key not configured: {error_msg}. Please set OPENROUTER_API_KEY in your .env file."
            )
        # Otherwise it's a RAG system not found
        raise HTTPException(status_code=404, detail=f"RAG system not found: {error_msg}")
    except Exception as e:
        error_msg = str(e)
        # Check for API key related errors
        if "OPENROUTER_API_KEY" in error_msg or "API key" in error_msg or "authentication" in error_msg.lower():
            raise HTTPException(
                status_code=401,
                detail=f"API key error: {error_msg}. Please check your OPENROUTER_API_KEY in .env file."
            )
        raise HTTPException(status_code=500, detail=f"Error generating explanation: {error_msg}")


# Helper functions

def _generate_comparison_matrix(rag_ids: List[str]) -> ComparisonMatrix:
    """Generate comparison matrix for RAG systems"""
    systems = [get_rag_system(rid) for rid in rag_ids]
    
    comparison_points = {
        "complexity": {s["id"]: s.get("complexity", "medium") for s in systems},
        "latency": {s["id"]: s.get("latency", "near_real_time") for s in systems},
        "accuracy": {s["id"]: s.get("accuracy", "medium") for s in systems},
        "scalability": {s["id"]: s.get("scalability", "medium") for s in systems},
        "best_for": {s["id"]: ", ".join(s.get("best_for", [])[:3]) for s in systems},
        "framework_support": {
            s["id"]: ", ".join(s.get("framework_support", [])) for s in systems
        }
    }
    
    return ComparisonMatrix(
        systems=rag_ids,
        comparison_points=comparison_points
    )


def _generate_follow_up_questions(requirements: UserRequirements) -> List[str]:
    """Generate follow-up questions if requirements are incomplete"""
    questions = []
    
    if not requirements.special_requirements:
        questions.append("Do you have any specific requirements or constraints not covered above?")
    
    if requirements.data_volume == "enterprise" and not requirements.scalability_requirement:
        questions.append("What are your specific scalability requirements for enterprise-scale data?")
    
    if requirements.use_case == "other":
        questions.append("Can you describe your specific use case in more detail?")
    
    return questions if questions else None


def _get_alternative_considerations(requirements: UserRequirements) -> List[str]:
    """Get alternative considerations for the user"""
    considerations = []
    
    if requirements.budget == "open_source":
        considerations.append("Consider self-hosting embedding models to reduce API costs")
    
    if requirements.latency_requirement == "real_time":
        considerations.append("For real-time requirements, consider implementing caching for frequent queries")
    
    if requirements.data_volume == "large":
        considerations.append("For large data volumes, consider distributed vector databases like Milvus or Weaviate")
    
    return considerations if considerations else None


def _estimate_cost(profile: dict, requirements: UserRequirements) -> str:
    """Estimate cost for a RAG system (simplified)"""
    complexity = profile.get("complexity", "medium")
    data_volume = requirements.data_volume
    
    if complexity == "low":
        base_cost = "Low"
    elif complexity == "medium":
        base_cost = "Medium"
    else:
        base_cost = "High"
    
    if data_volume == "enterprise":
        cost_level = "High (consider self-hosting for cost optimization)"
    elif data_volume == "large":
        cost_level = f"{base_cost} to High"
    else:
        cost_level = base_cost
    
    return f"Estimated cost: {cost_level}. Factors: API calls, embedding generation, vector storage, compute resources."


def _get_architecture_overview(rag_id: str) -> str:
    """Get architecture overview for a RAG system"""
    profile = get_rag_system(rag_id)
    
    overviews = {
        "basic_rag": "Simple pipeline: query embedding → vector search → context assembly → LLM generation",
        "advanced_rag": "Enhanced pipeline with query expansion, hybrid search, reranking, and compression",
        "self_rag": "Iterative pipeline with self-reflection and quality assessment loops",
        "adaptive_rag": "Dual-path architecture with query classification routing to simple or complex RAG",
        "agentic_rag": "Agent-based architecture with planning, tool selection, and multi-step execution",
        "graph_rag": "Graph-based architecture with entity extraction, relationship modeling, and graph traversal"
    }
    
    return overviews.get(rag_id, profile.get("description", "Custom RAG architecture"))


def _get_key_components(rag_id: str) -> List[str]:
    """Get key components for a RAG system"""
    components_map = {
        "basic_rag": ["Document Loader", "Text Splitter", "Embedding Model", "Vector Store", "Retriever", "LLM"],
        "advanced_rag": ["Document Loader", "Text Splitter", "Embedding Model", "Vector Store", "Hybrid Retriever", "Reranker", "Compressor", "LLM"],
        "self_rag": ["Retriever", "LLM Generator", "Self-Reflection Module", "Quality Assessor", "Iterative Controller"],
        "adaptive_rag": ["Query Classifier", "Simple RAG Path", "Complex RAG Path", "Router", "LLM"],
        "agentic_rag": ["Agent Planner", "Tool Selector", "RAG Tool", "Other Tools", "Agent Executor", "LLM"],
        "graph_rag": ["Entity Extractor", "Knowledge Graph Builder", "Graph Database", "Graph Traverser", "Context Assembler", "LLM"]
    }
    
    return components_map.get(rag_id, ["Document Processing", "Vector Store", "Retriever", "LLM"])
