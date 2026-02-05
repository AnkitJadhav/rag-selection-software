"""
Pydantic schemas for recommendation responses
"""
from typing import List, Optional, Dict, Any, Literal
from pydantic import BaseModel, Field


class RAGSystemInfo(BaseModel):
    """Basic information about a RAG system"""
    id: str
    name: str
    description: str
    complexity: Literal["low", "medium", "high"]
    best_for: List[str]
    pros: List[str]
    cons: List[str]


class CodeTemplate(BaseModel):
    """Code template for a specific framework"""
    framework: str
    language: str = "python"
    code: str
    dependencies: List[str]
    setup_instructions: str


class ArchitectureDiagram(BaseModel):
    """Architecture diagram information"""
    type: str = "mermaid"
    diagram: str
    description: str


class ImplementationStep(BaseModel):
    """A single step in the implementation roadmap"""
    step_number: int
    title: str
    description: str
    estimated_time: str
    dependencies: List[str] = Field(default_factory=list)


class PerformanceMetrics(BaseModel):
    """Performance characteristics"""
    expected_latency: str
    accuracy_level: str
    resource_usage: str
    scalability: str


class RAGRecommendation(BaseModel):
    """A single RAG system recommendation"""
    rag_system_id: str
    rag_system_name: str
    confidence_score: float = Field(ge=0.0, le=1.0)
    explanation: str
    why_recommended: List[str]
    why_not_recommended: Optional[List[str]] = None
    code_templates: List[CodeTemplate]
    architecture_diagram: ArchitectureDiagram
    implementation_roadmap: List[ImplementationStep]
    performance_metrics: PerformanceMetrics
    integration_guide: str
    testing_strategy: str
    cost_estimation: Optional[str] = None


class ComparisonMatrix(BaseModel):
    """Comparison between multiple RAG systems"""
    systems: List[str]
    comparison_points: Dict[str, Dict[str, Any]]


class RecommendationResponse(BaseModel):
    """Complete recommendation response"""
    top_recommendations: List[RAGRecommendation] = Field(
        description="Top 3 recommended RAG systems"
    )
    comparison_matrix: ComparisonMatrix
    follow_up_questions: Optional[List[str]] = Field(
        default=None,
        description="Questions to clarify requirements if needed"
    )
    alternative_considerations: Optional[List[str]] = None


class RAGSystemDetail(BaseModel):
    """Detailed information about a specific RAG system"""
    id: str
    name: str
    full_description: str
    architecture_overview: str
    key_components: List[str]
    use_cases: List[str]
    when_to_use: List[str]
    when_not_to_use: List[str]
    complexity: str
    framework_support: List[str]
    performance_characteristics: Dict[str, Any]
    example_code: Optional[str] = None
