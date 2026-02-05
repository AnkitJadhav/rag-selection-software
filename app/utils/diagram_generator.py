"""
Diagram Generator Utility
Generates Mermaid diagrams for RAG system architectures
"""
from typing import Dict, Any


class DiagramGenerator:
    """Generates architecture diagrams for RAG systems"""
    
    @staticmethod
    def generate_diagram(rag_system_id: str) -> str:
        """Generate Mermaid diagram for a RAG system"""
        if rag_system_id in ["basic_rag", "standard_rag"]:
            return DiagramGenerator._basic_rag_diagram()
        elif rag_system_id == "advanced_rag":
            return DiagramGenerator._advanced_rag_diagram()
        elif rag_system_id == "self_rag":
            return DiagramGenerator._self_rag_diagram()
        elif rag_system_id == "adaptive_rag":
            return DiagramGenerator._adaptive_rag_diagram()
        elif rag_system_id == "agentic_rag":
            return DiagramGenerator._agentic_rag_diagram()
        elif rag_system_id == "graph_rag":
            return DiagramGenerator._graph_rag_diagram()
        elif rag_system_id == "parent_child_rag":
            return DiagramGenerator._parent_child_rag_diagram()
        elif rag_system_id == "memory_augmented_rag":
            return DiagramGenerator._memory_augmented_rag_diagram()
        elif rag_system_id == "streaming_rag":
            return DiagramGenerator._streaming_rag_diagram()
        elif rag_system_id == "recursive_multistep_rag":
            return DiagramGenerator._recursive_multistep_rag_diagram()
        else:
            return DiagramGenerator._generic_rag_diagram(rag_system_id)
    
    @staticmethod
    def _basic_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Embedding]
    B --> C[Vector Store Search]
    C --> D[Retrieve Top K Chunks]
    D --> E[Context Assembly]
    E --> F[LLM Generation]
    F --> G[Response]
    
    H[Documents] --> I[Text Splitting]
    I --> J[Chunk Embedding]
    J --> K[Vector Store]
    K --> C
"""
    
    @staticmethod
    def _advanced_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Expansion]
    B --> C[Hybrid Search]
    C --> D[Retrieve Top K]
    D --> E[Reranking]
    E --> F[Context Compression]
    F --> G[LLM Generation]
    G --> H[Response]
    
    I[Documents] --> J[Chunking]
    J --> K[Embedding]
    K --> L[Vector Store]
    L --> C
    L --> M[Keyword Index]
    M --> C
"""
    
    @staticmethod
    def _self_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Retrieval]
    B --> C[Generate Response]
    C --> D[Self-Reflection]
    D --> E{Need Retrieval?}
    E -->|Yes| B
    E -->|No| F{Response Quality OK?}
    F -->|No| C
    F -->|Yes| G[Final Response]
"""
    
    @staticmethod
    def _adaptive_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Classifier]
    B -->|Simple| C[Basic RAG]
    B -->|Complex| D[Advanced RAG]
    C --> E[Response]
    D --> E
    
    F[Documents] --> G[Vector Store]
    G --> C
    G --> D
"""
    
    @staticmethod
    def _agentic_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Agent Planner]
    B --> C[Tool Selection]
    C --> D[RAG Retrieval]
    C --> E[Other Tools]
    D --> F[Agent Executor]
    E --> F
    F --> G{Task Complete?}
    G -->|No| B
    G -->|Yes| H[Response]
"""
    
    @staticmethod
    def _graph_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Analysis]
    B --> C[Graph Traversal]
    C --> D[Entity Retrieval]
    D --> E[Relationship Extraction]
    E --> F[Context Assembly]
    F --> G[LLM Generation]
    G --> H[Response]
    
    I[Documents] --> J[Entity Extraction]
    J --> K[Knowledge Graph]
    K --> C
"""
    
    @staticmethod
    def _parent_child_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Child Chunk Retrieval]
    B --> C[Parent Document Lookup]
    C --> D[Context Assembly]
    D --> E[LLM Generation]
    E --> F[Response]
    
    G[Documents] --> H[Parent Document]
    H --> I[Child Chunks]
    I --> J[Vector Store]
    J --> B
    H --> K[Document Store]
    K --> C
"""
    
    @staticmethod
    def _memory_augmented_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Processing]
    B --> C[Memory Retrieval]
    C --> D[Document Retrieval]
    D --> E[Context Assembly]
    E --> F[LLM Generation]
    F --> G[Response]
    G --> H[Memory Storage]
    H --> C
    
    I[Documents] --> J[Vector Store]
    J --> D
    K[Memory Store] --> C
"""
    
    @staticmethod
    def _streaming_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Query Processing]
    B --> C[Stream Processing]
    C --> D[Real-time Retrieval]
    D --> E[Live Context]
    E --> F[LLM Generation]
    F --> G[Response]
    
    H[Data Streams] --> C
    I[Stream Buffer] --> D
"""
    
    @staticmethod
    def _recursive_multistep_rag_diagram() -> str:
        return """flowchart TD
    A[User Query] --> B[Step 1: Initial Retrieval]
    B --> C[Step 1: Generation]
    C --> D{Need More Info?}
    D -->|Yes| E[Step 2: Refined Retrieval]
    E --> F[Step 2: Generation]
    F --> D
    D -->|No| G[Final Response]
    
    H[Documents] --> I[Vector Store]
    I --> B
    I --> E
"""
    
    @staticmethod
    def _generic_rag_diagram(rag_system_id: str) -> str:
        return f"""flowchart TD
    A[User Query] --> B[Query Processing]
    B --> C[Retrieval]
    C --> D[Context Processing]
    D --> E[LLM Generation]
    E --> F[Response]
    
    G[Documents] --> H[Processing]
    H --> I[Storage]
    I --> C
    
    style A fill:#e1f5ff
    style F fill:#e1f5ff
    style G fill:#fff4e1
    style I fill:#fff4e1
"""
