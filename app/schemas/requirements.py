"""
Pydantic schemas for user requirements input
"""
from typing import Optional, Literal, List
from pydantic import BaseModel, Field


class ExistingInfrastructure(BaseModel):
    """Existing infrastructure details"""
    vector_db: Optional[List[Literal["none", "pinecone", "weaviate", "chroma", "qdrant", "milvus", "faiss", "other"]]] = ["none"]
    llm_provider: Optional[List[Literal["openrouter", "openai", "anthropic", "local", "other"]]] = ["openrouter"]
    embedding_model: Optional[str] = None
    existing_rag: Optional[bool] = False


class UserRequirements(BaseModel):
    """User requirements for RAG system recommendation"""
    data_type: List[Literal["text", "structured", "multi_modal", "graph", "mixed"]] = Field(
        default=["text"],
        description="Type(s) of data to be processed (can select multiple)"
    )
    data_volume: Literal["small", "medium", "large", "enterprise"] = Field(
        description="Volume of data (small: <1GB, medium: 1-100GB, large: 100GB-1TB, enterprise: >1TB)"
    )
    use_case: List[Literal[
        "question_answering",
        "summarization",
        "analysis",
        "agentic_tasks",
        "search",
        "conversational",
        "document_understanding",
        "other"
    ]] = Field(
        default=["question_answering"],
        description="Use case(s) for the RAG system (can select multiple)"
    )
    latency_requirement: List[Literal["real_time", "near_real_time", "batch", "flexible"]] = Field(
        default=["near_real_time"],
        description="Latency requirements (can select multiple)"
    )
    accuracy_priority: List[Literal["high", "medium", "low"]] = Field(
        default=["medium"],
        description="Priority for accuracy vs speed (can select multiple)"
    )
    budget: List[Literal["open_source", "cloud_apis", "self_hosted", "mixed"]] = Field(
        default=["open_source"],
        description="Budget constraints (can select multiple)"
    )
    industry: Optional[List[Literal[
        "general", "healthcare", "legal", "finance", "education", 
        "ecommerce", "research", "customer_support", "other"
    ]]] = Field(
        default=None,
        description="Industry/domain (can select multiple)"
    )
    data_sources: Optional[List[Literal[
        "documents", "databases", "apis", "streaming", "knowledge_graphs", "multimodal", "other"
    ]]] = Field(
        default=None,
        description="Data sources (can select multiple)"
    )
    special_features: Optional[List[Literal[
        "privacy_preserving", "real_time_updates", "long_term_memory", 
        "multi_step_reasoning", "error_correction", "tool_integration",
        "custom_components", "multi_modal", "graph_relationships", 
        "conversation_context", "hypothetical_queries", "query_expansion",
        "self_correction", "adaptive_routing", "hybrid_retrieval", "other"
    ]]] = Field(
        default=None,
        description="Special features needed (can select multiple)"
    )
    query_complexity: Optional[List[Literal[
        "simple_explicit", "implicit_abstract", "multi_step", "conversational", "mixed"
    ]]] = Field(
        default=None,
        description="Types of queries you'll handle (can select multiple)"
    )
    retrieval_strategy: Optional[List[Literal[
        "semantic_only", "keyword_only", "hybrid", "hypothesis_guided",
        "context_aware", "graph_based", "multi_pass", "adaptive"
    ]]] = Field(
        default=None,
        description="Preferred retrieval approach (can select multiple)"
    )
    domain_scope: Optional[Literal[
        "single_domain", "multi_domain", "open_domain", "cross_domain"
    ]] = Field(
        default=None,
        description="Scope of knowledge domain"
    )
    team_expertise: Optional[Literal["beginner", "intermediate", "advanced", "expert"]] = Field(
        default="intermediate",
        description="Team's technical expertise level"
    )
    timeline: Optional[Literal["urgent", "normal", "flexible"]] = Field(
        default="normal",
        description="Implementation timeline"
    )
    existing_infrastructure: Optional[ExistingInfrastructure] = Field(
        default_factory=ExistingInfrastructure,
        description="Existing infrastructure details"
    )
    complexity_tolerance: Optional[List[Literal["low", "medium", "high"]]] = Field(
        default=["medium"],
        description="Tolerance for system complexity (can select multiple)"
    )
    scalability_requirement: Optional[List[Literal["low", "medium", "high"]]] = Field(
        default=["medium"],
        description="Scalability requirements (can select multiple)"
    )
    special_requirements: Optional[str] = Field(
        default=None,
        description="Any special requirements or constraints (free text)"
    )
