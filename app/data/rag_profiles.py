"""
RAG System Profiles Knowledge Base
Contains detailed information about different RAG architectures
"""
from typing import Dict, List, Any


RAG_PROFILES: Dict[str, Dict[str, Any]] = {
    "standard_rag": {
        "id": "standard_rag",
        "name": "Standard RAG",
        "description": "Basic retrieval-augmented generation with RAG-Sequence and RAG-Token variants. Simple retrieval and generation integration",
        "complexity": "low",
        "best_for": [
            "Simple Q&A systems",
            "Document search",
            "Getting started with RAG",
            "Low-latency requirements"
        ],
        "pros": [
            "Improved accuracy over basic LLM",
            "Reduced hallucinations",
            "Simple to implement",
            "Low latency",
            "Easy to understand and debug"
        ],
        "cons": [
            "Limited accuracy for complex queries",
            "No query refinement",
            "May retrieve irrelevant chunks",
            "No self-correction mechanism"
        ],
        "use_cases": ["question_answering", "search", "document_understanding"],
        "latency": "real_time",
        "accuracy": "medium",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack", "vanilla"],
        "tooling_examples": ["Hugging Face Transformers", "Facebook's RAG Implementation", "LangChain"],
        "when_to_use": [
            "General-purpose QA systems",
            "Initial RAG implementations",
            "Fast response time is critical",
            "Starting point for RAG"
        ],
        "when_not_to_use": [
            "Complex reasoning required",
            "High accuracy is critical",
            "Multi-step queries",
            "Need for self-correction"
        ],
        "unique_capabilities": [
            "Direct query-to-retrieval-to-generation pipeline",
            "No query transformation or refinement",
            "Single-pass retrieval and generation",
            "RAG-Sequence and RAG-Token variants",
            "Baseline RAG implementation"
        ],
        "unique_identifiers": {
            "query_transformation": False,
            "retrieval_passes": 1,
            "generation_passes": 1,
            "self_correction": False,
            "special_feature": "baseline_rag"
        }
    },
    "basic_rag": {
        "id": "basic_rag",
        "name": "Basic RAG",
        "description": "Simple retrieval-augmented generation with direct document retrieval and LLM generation (alias for Standard RAG)",
        "complexity": "low",
        "best_for": [
            "Simple Q&A systems",
            "Document search",
            "Getting started with RAG",
            "Low-latency requirements"
        ],
        "pros": [
            "Simple to implement",
            "Low latency",
            "Easy to understand and debug",
            "Minimal infrastructure requirements"
        ],
        "cons": [
            "Limited accuracy for complex queries",
            "No query refinement",
            "May retrieve irrelevant chunks",
            "No self-correction mechanism"
        ],
        "use_cases": ["question_answering", "search", "document_understanding"],
        "latency": "real_time",
        "accuracy": "medium",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack", "vanilla"],
        "when_to_use": [
            "Simple use cases",
            "Fast response time is critical",
            "Limited development resources",
            "Starting point for RAG implementation"
        ],
        "when_not_to_use": [
            "Complex reasoning required",
            "High accuracy is critical",
            "Multi-step queries",
            "Need for self-correction"
        ],
        "unique_capabilities": [
            "Simplest possible RAG implementation",
            "Direct embedding-based retrieval",
            "No advanced features or optimizations",
            "Minimal components: retriever + generator",
            "Entry-level RAG architecture"
        ],
        "unique_identifiers": {
            "query_transformation": False,
            "retrieval_passes": 1,
            "generation_passes": 1,
            "self_correction": False,
            "special_feature": "minimal_rag",
            "optimization_level": "none"
        }
    },
    "advanced_rag": {
        "id": "advanced_rag",
        "name": "Advanced RAG",
        "description": "Enhanced RAG with reranking, query expansion, hybrid search, and multiple retrieval strategies",
        "complexity": "medium",
        "best_for": [
            "Production Q&A systems",
            "High accuracy requirements",
            "Complex document search",
            "Enterprise applications"
        ],
        "pros": [
            "Improved accuracy through reranking",
            "Better query understanding",
            "Hybrid search capabilities",
            "Production-ready"
        ],
        "cons": [
            "Higher latency",
            "More complex to implement",
            "Requires additional components (reranker)",
            "Higher computational cost"
        ],
        "use_cases": ["question_answering", "analysis", "search"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack"],
        "tooling_examples": ["LangChain", "LlamaIndex", "Haystack", "Cohere Rerank"],
        "when_to_use": [
            "Production systems",
            "Accuracy is important",
            "Complex queries",
            "Have resources for optimization"
        ],
        "when_not_to_use": [
            "Real-time latency requirements",
            "Simple use cases",
            "Limited computational resources"
        ]
    },
    "self_rag": {
        "id": "self_rag",
        "name": "Self-RAG",
        "description": "RAG with self-reflection and refinement, where the model evaluates and improves its own responses",
        "complexity": "high",
        "best_for": [
            "High accuracy requirements",
            "Complex reasoning tasks",
            "Quality-critical applications",
            "Research and analysis"
        ],
        "pros": [
            "Self-correction capability",
            "Higher accuracy",
            "Quality control built-in",
            "Adaptive retrieval"
        ],
        "cons": [
            "High latency (multiple LLM calls)",
            "Complex implementation",
            "Higher cost",
            "Requires strong LLM"
        ],
        "use_cases": ["analysis", "question_answering", "agentic_tasks"],
        "latency": "batch",
        "accuracy": "very_high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["OpenAI GPT Models with Fine-Tuning", "Human-in-the-Loop Platforms", "LangChain"],
        "when_to_use": [
            "Content creation tools",
            "Educational platforms requiring high accuracy",
            "Accuracy is paramount",
            "Complex reasoning needed",
            "Can tolerate higher latency",
            "Quality over speed"
        ],
        "when_not_to_use": [
            "Real-time requirements",
            "Simple queries",
            "Cost-sensitive applications",
            "Limited LLM budget"
        ]
    },
    "corrective_rag": {
        "id": "corrective_rag",
        "name": "Corrective RAG",
        "description": "RAG system that detects errors and automatically corrects them through iterative refinement",
        "complexity": "high",
        "best_for": [
            "Error-sensitive applications",
            "Medical/legal domains",
            "High-stakes decision making",
            "Quality assurance systems"
        ],
        "pros": [
            "Error detection and correction",
            "High reliability",
            "Iterative improvement",
            "Domain-specific accuracy"
        ],
        "cons": [
            "Very high latency",
            "Complex architecture",
            "Multiple LLM calls",
            "High computational cost"
        ],
        "use_cases": ["analysis", "question_answering", "document_understanding"],
        "latency": "batch",
        "accuracy": "very_high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "when_to_use": [
            "Zero-tolerance for errors",
            "Critical applications",
            "Domain-specific accuracy needed",
            "Can afford latency"
        ],
        "when_not_to_use": [
            "Real-time systems",
            "General-purpose applications",
            "Cost-sensitive",
            "Simple use cases"
        ]
    },
    "adaptive_rag": {
        "id": "adaptive_rag",
        "name": "Adaptive RAG",
        "description": "Dynamically routes queries to simple or complex RAG based on query complexity",
        "complexity": "medium",
        "best_for": [
            "Mixed query complexity",
            "Cost optimization",
            "Balanced performance",
            "Production systems with varied use cases"
        ],
        "pros": [
            "Optimal resource usage",
            "Balanced latency/accuracy",
            "Cost-effective",
            "Handles both simple and complex queries"
        ],
        "cons": [
            "Requires query classification",
            "More complex routing logic",
            "May misclassify queries",
            "Two systems to maintain"
        ],
        "use_cases": ["question_answering", "conversational", "agentic_tasks"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex"],
        "when_to_use": [
            "Mixed query types",
            "Cost optimization needed",
            "Production with varied load",
            "Want best of both worlds"
        ],
        "when_not_to_use": [
            "Uniform query complexity",
            "Simple routing sufficient",
            "Limited development resources"
        ]
    },
    "modular_rag": {
        "id": "modular_rag",
        "name": "Modular RAG",
        "description": "Composable RAG system with interchangeable components for retrieval, generation, and post-processing",
        "complexity": "high",
        "best_for": [
            "Custom requirements",
            "Research and experimentation",
            "Flexible architectures",
            "Component-level optimization"
        ],
        "pros": [
            "Highly customizable",
            "Component-level optimization",
            "Flexible architecture",
            "Easy to experiment"
        ],
        "cons": [
            "Complex to design",
            "Requires deep understanding",
            "More components to manage",
            "Higher maintenance"
        ],
        "use_cases": ["analysis", "agentic_tasks", "other"],
        "latency": "flexible",
        "accuracy": "flexible",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack"],
        "when_to_use": [
            "Unique requirements",
            "Need fine-grained control",
            "Research/experimentation",
            "Custom workflows"
        ],
        "when_not_to_use": [
            "Standard use cases",
            "Quick implementation needed",
            "Limited expertise"
        ]
    },
    "agentic_rag": {
        "id": "agentic_rag",
        "name": "Agentic RAG",
        "description": "RAG system with agent capabilities for multi-step reasoning, tool use, and autonomous task completion",
        "complexity": "very_high",
        "best_for": [
            "Complex multi-step tasks",
            "Autonomous agents",
            "Tool integration",
            "Advanced reasoning"
        ],
        "pros": [
            "Multi-step reasoning",
            "Tool integration",
            "Autonomous operation",
            "Complex task handling"
        ],
        "cons": [
            "Very complex",
            "High latency",
            "Requires agent framework",
            "Difficult to debug"
        ],
        "use_cases": ["agentic_tasks", "analysis", "conversational"],
        "latency": "batch",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["LangChain Agents", "OpenAI GPT-4 with Plugins", "Microsoft Semantic Kernel"],
        "when_to_use": [
            "Personal assistants",
            "Research aids",
            "Customer service bots needing dynamic interaction",
            "Multi-step reasoning needed",
            "Tool integration required",
            "Autonomous agents",
            "Complex workflows"
        ],
        "when_not_to_use": [
            "Simple Q&A",
            "Real-time requirements",
            "Limited complexity",
            "Quick implementation"
        ]
    },
    "graph_rag": {
        "id": "graph_rag",
        "name": "Graph RAG",
        "description": "RAG system using knowledge graphs for structured relationship understanding and retrieval",
        "complexity": "high",
        "best_for": [
            "Structured data",
            "Relationship queries",
            "Knowledge graphs",
            "Entity-relationship understanding"
        ],
        "pros": [
            "Relationship understanding",
            "Structured knowledge",
            "Better for complex queries",
            "Graph-based reasoning"
        ],
        "cons": [
            "Requires graph database",
            "Complex setup",
            "Graph construction overhead",
            "Higher infrastructure cost"
        ],
        "use_cases": ["analysis", "question_answering", "structured"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["Neo4j Graph Database", "Apache Jena", "Stardog"],
        "when_to_use": [
            "Expert systems in medicine, law, engineering",
            "Semantic search engines",
            "Structured data available",
            "Relationship queries",
            "Knowledge graph exists",
            "Complex entity queries"
        ],
        "when_not_to_use": [
            "Unstructured text only",
            "Simple queries",
            "No graph infrastructure",
            "Quick setup needed"
        ]
    },
    "multimodal_rag": {
        "id": "multimodal_rag",
        "name": "Multi-modal RAG",
        "description": "RAG system supporting text, images, video, and other modalities",
        "complexity": "high",
        "best_for": [
            "Multi-modal data",
            "Image/video understanding",
            "Rich content retrieval",
            "Visual Q&A"
        ],
        "pros": [
            "Multi-modal support",
            "Rich content understanding",
            "Visual reasoning",
            "Comprehensive retrieval"
        ],
        "cons": [
            "Complex architecture",
            "Higher computational cost",
            "Multiple embedding models",
            "Larger infrastructure"
        ],
        "use_cases": ["multi_modal", "document_understanding", "other"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["OpenAI's CLIP", "TensorFlow Hub Models", "PyTorch Multi-Modal Libraries"],
        "when_to_use": [
            "Image captioning",
            "Video summarization",
            "Multi-modal assistants",
            "Multi-modal data",
            "Images/videos in corpus",
            "Visual understanding needed",
            "Rich content"
        ],
        "when_not_to_use": [
            "Text-only data",
            "Simple text Q&A",
            "Limited resources",
            "Standard use cases"
        ]
    },
    "parent_child_rag": {
        "id": "parent_child_rag",
        "name": "Parent-Child RAG",
        "description": "Hierarchical chunking with parent documents and child chunks for better context preservation",
        "complexity": "medium",
        "best_for": [
            "Long documents",
            "Context preservation",
            "Document-level understanding",
            "Structured documents"
        ],
        "pros": [
            "Better context",
            "Document-level retrieval",
            "Hierarchical understanding",
            "Improved accuracy"
        ],
        "cons": [
            "More complex chunking",
            "Larger storage",
            "More retrieval logic",
            "Higher memory usage"
        ],
        "use_cases": ["document_understanding", "question_answering", "analysis"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex"],
        "when_to_use": [
            "Long documents",
            "Context is critical",
            "Document-level queries",
            "Structured documents"
        ],
        "when_not_to_use": [
            "Short documents",
            "Simple chunks sufficient",
            "Minimal context needed"
        ]
    },
    "sentence_window_rag": {
        "id": "sentence_window_rag",
        "name": "Sentence Window RAG",
        "description": "Context-aware retrieval using sentence windows with surrounding context",
        "complexity": "medium",
        "best_for": [
            "Context-sensitive queries",
            "Sentence-level precision",
            "Better context understanding",
            "Fine-grained retrieval"
        ],
        "pros": [
            "Better context",
            "Sentence-level precision",
            "Improved accuracy",
            "Context-aware retrieval"
        ],
        "cons": [
            "More complex chunking",
            "Larger chunks",
            "More storage",
            "Slightly higher latency"
        ],
        "use_cases": ["question_answering", "document_understanding", "analysis"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "high",
        "framework_support": ["llamaindex", "langchain"],
        "when_to_use": [
            "Context is important",
            "Sentence-level queries",
            "Better accuracy needed",
            "Can handle larger chunks"
        ],
        "when_not_to_use": [
            "Simple retrieval sufficient",
            "Minimal context needed",
            "Very strict latency"
        ]
    },
    "hybrid_rag": {
        "id": "hybrid_rag",
        "name": "Hybrid RAG",
        "description": "Combines multiple retrieval strategies (semantic, keyword, graph) for comprehensive retrieval",
        "complexity": "high",
        "best_for": [
            "Comprehensive retrieval",
            "Mixed query types",
            "Maximum coverage",
            "Production systems"
        ],
        "pros": [
            "Multiple retrieval strategies",
            "Better coverage",
            "Handles various query types",
            "Robust retrieval"
        ],
        "cons": [
            "Complex architecture",
            "Higher latency",
            "More components",
            "Higher cost"
        ],
        "use_cases": ["question_answering", "search", "analysis"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack"],
        "tooling_examples": ["Elasticsearch with KNN Plugin", "FAISS by Facebook AI", "Hybrid Retrieval Libraries"],
        "when_to_use": [
            "Complex QA systems",
            "Search engines needing both lexical and semantic matching",
            "Maximum retrieval quality",
            "Mixed query types",
            "Production systems",
            "Can handle complexity"
        ],
        "when_not_to_use": [
            "Simple use cases",
            "Real-time latency critical",
            "Limited resources"
        ]
    },
    "memory_augmented_rag": {
        "id": "memory_augmented_rag",
        "name": "Memory-Augmented RAG",
        "description": "RAG system with external memory storage and retrieval for maintaining continuity and personalization",
        "complexity": "medium",
        "best_for": [
            "Chatbots maintaining long-term context",
            "Personalized recommendations",
            "Conversational systems",
            "User-specific applications"
        ],
        "pros": [
            "Continuity across sessions",
            "Personalization",
            "Long-term memory",
            "User context preservation"
        ],
        "cons": [
            "Requires memory storage",
            "Privacy considerations",
            "More complex architecture",
            "Storage overhead"
        ],
        "use_cases": ["conversational", "question_answering", "other"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["Redis for Session Storage", "Amazon DynamoDB", "Pinecone Vector Database"],
        "when_to_use": [
            "Chatbots maintaining long-term context",
            "Personalized recommendations",
            "User-specific applications",
            "Need for conversation history"
        ],
        "when_not_to_use": [
            "Stateless applications",
            "Privacy-sensitive without consent",
            "Simple one-off queries",
            "No personalization needed"
        ]
    },
    "federated_rag": {
        "id": "federated_rag",
        "name": "Federated RAG",
        "description": "Decentralized RAG system with privacy-preserving data sources across organizations",
        "complexity": "very_high",
        "best_for": [
            "Healthcare systems handling sensitive data",
            "Collaborative platforms across organizations",
            "Privacy-critical applications",
            "Multi-organization data sharing"
        ],
        "pros": [
            "Data security",
            "Privacy preservation",
            "Compliance with regulations",
            "Decentralized architecture"
        ],
        "cons": [
            "Very complex implementation",
            "Coordination overhead",
            "Higher latency",
            "Requires specialized infrastructure"
        ],
        "use_cases": ["analysis", "question_answering", "other"],
        "latency": "batch",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "custom"],
        "tooling_examples": ["TensorFlow Federated", "PySyft by OpenMinded", "Federated Learning Libraries"],
        "when_to_use": [
            "Healthcare systems handling sensitive data",
            "Collaborative platforms across organizations",
            "Privacy-critical applications",
            "Regulatory compliance required"
        ],
        "when_not_to_use": [
            "Single organization",
            "Public data",
            "Real-time requirements",
            "Simple use cases"
        ]
    },
    "streaming_rag": {
        "id": "streaming_rag",
        "name": "Streaming RAG",
        "description": "Real-time data retrieval and generation for live, up-to-date information",
        "complexity": "high",
        "best_for": [
            "Live reporting",
            "Financial tickers",
            "Social media monitoring",
            "Real-time data feeds"
        ],
        "pros": [
            "Up-to-date information",
            "Low latency",
            "Real-time updates",
            "Dynamic content"
        ],
        "cons": [
            "Complex streaming infrastructure",
            "Higher computational cost",
            "Requires stream processing",
            "More complex to maintain"
        ],
        "use_cases": ["question_answering", "search", "other"],
        "latency": "real_time",
        "accuracy": "medium",
        "scalability": "high",
        "framework_support": ["langchain", "custom"],
        "tooling_examples": ["Apache Kafka Streams", "Amazon Kinesis", "Spark Streaming"],
        "when_to_use": [
            "Live reporting",
            "Financial tickers",
            "Social media monitoring",
            "Real-time data requirements"
        ],
        "when_not_to_use": [
            "Static document corpus",
            "Batch processing sufficient",
            "Limited real-time data",
            "Simple use cases"
        ]
    },
    "odqa_rag": {
        "id": "odqa_rag",
        "name": "ODQA RAG (Open-Domain Question Answering)",
        "description": "Broad knowledge base RAG with dynamic retrieval for diverse queries across domains",
        "complexity": "medium",
        "best_for": [
            "Search engines",
            "Virtual assistants handling diverse queries",
            "General knowledge systems",
            "Open-domain applications"
        ],
        "pros": [
            "Broad applicability",
            "Dynamic responses",
            "Handles diverse queries",
            "General-purpose"
        ],
        "cons": [
            "May lack domain depth",
            "Requires large knowledge base",
            "Less specialized",
            "Higher storage needs"
        ],
        "use_cases": ["question_answering", "search", "conversational"],
        "latency": "near_real_time",
        "accuracy": "medium",
        "scalability": "high",
        "framework_support": ["langchain", "llamaindex", "haystack"],
        "tooling_examples": ["Elasticsearch", "Haystack by Deepset", "Hugging Face Transformers"],
        "when_to_use": [
            "Search engines",
            "Virtual assistants handling diverse queries",
            "General knowledge applications",
            "Open-domain requirements"
        ],
        "when_not_to_use": [
            "Domain-specific expertise needed",
            "Specialized knowledge required",
            "Narrow use cases",
            "Deep domain understanding"
        ],
        "unique_capabilities": [
            "Open-domain knowledge retrieval across multiple domains",
            "Dynamic retrieval for diverse, unrelated queries",
            "General-purpose knowledge base without domain specialization",
            "Handles questions from any domain in single system"
        ],
        "unique_identifiers": {
            "domain_scope": "open_domain",
            "knowledge_breadth": "broad",
            "specialization_level": "general_purpose",
            "query_diversity": "very_high",
            "special_feature": "cross_domain_retrieval"
        }
    },
    "contextual_retrieval_rag": {
        "id": "contextual_retrieval_rag",
        "name": "Contextual Retrieval RAG",
        "description": "Context-aware retrieval using conversation history for personalization and coherence",
        "complexity": "medium",
        "best_for": [
            "Conversational AI",
            "Customer support chatbots maintaining session context",
            "Multi-turn dialogues",
            "Context-dependent queries"
        ],
        "pros": [
            "Personalization",
            "Coherence across turns",
            "Context-aware responses",
            "Better conversation flow"
        ],
        "cons": [
            "Requires conversation history",
            "More complex retrieval",
            "Storage overhead",
            "Context management complexity"
        ],
        "use_cases": ["conversational", "question_answering", "other"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["Dialogflow by Google", "Rasa Open Source", "Microsoft Bot Framework"],
        "when_to_use": [
            "Conversational AI",
            "Customer support chatbots maintaining session context",
            "Multi-turn dialogues",
            "Context-dependent applications"
        ],
        "when_not_to_use": [
            "Single-turn queries",
            "Stateless applications",
            "No conversation history",
            "Simple Q&A"
        ],
        "unique_capabilities": [
            "Uses conversation history to inform retrieval",
            "Maintains context across multiple turns",
            "Personalizes retrieval based on previous interactions",
            "Context-dependent document selection",
            "Session-aware retrieval"
        ],
        "unique_identifiers": {
            "uses_conversation_history": True,
            "multi_turn_support": True,
            "context_awareness": "high",
            "stateful": True,
            "special_feature": "conversation_context"
        }
    },
    "knowledge_enhanced_rag": {
        "id": "knowledge_enhanced_rag",
        "name": "Knowledge-Enhanced RAG",
        "description": "RAG system integrating structured knowledge bases for factual accuracy and domain expertise",
        "complexity": "high",
        "best_for": [
            "Educational tools",
            "Professional domain applications (legal, medical)",
            "Factual accuracy critical",
            "Domain expertise required"
        ],
        "pros": [
            "Factual accuracy",
            "Domain expertise",
            "Structured knowledge integration",
            "High reliability"
        ],
        "cons": [
            "Requires knowledge base construction",
            "Complex integration",
            "Maintenance overhead",
            "Domain-specific setup"
        ],
        "use_cases": ["analysis", "question_answering", "other"],
        "latency": "near_real_time",
        "accuracy": "very_high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["Knowledge Graph Embeddings Libraries", "OWL API", "Apache Jena"],
        "when_to_use": [
            "Educational tools",
            "Professional domain applications (legal, medical)",
            "Factual accuracy critical",
            "Domain expertise required"
        ],
        "when_not_to_use": [
            "General-purpose applications",
            "No structured knowledge available",
            "Simple use cases",
            "Quick implementation needed"
        ]
    },
    "domain_specific_rag": {
        "id": "domain_specific_rag",
        "name": "Domain-Specific RAG",
        "description": "Customized RAG system for specific industries or fields with specialized knowledge and compliance",
        "complexity": "high",
        "best_for": [
            "Legal research assistants",
            "Medical diagnosis support",
            "Financial analysis tools",
            "Industry-specific applications"
        ],
        "pros": [
            "Relevance to domain",
            "Compliance with regulations",
            "Trustworthiness",
            "Specialized accuracy"
        ],
        "cons": [
            "Requires domain expertise",
            "Custom development needed",
            "Higher maintenance",
            "Less generalizable"
        ],
        "use_cases": ["analysis", "question_answering", "other"],
        "latency": "near_real_time",
        "accuracy": "very_high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex", "custom"],
        "tooling_examples": ["LexPredict Contract Analytics", "Watson Health", "Financial NLP Tools"],
        "when_to_use": [
            "Legal research assistants",
            "Medical diagnosis support",
            "Financial analysis tools",
            "Industry-specific requirements"
        ],
        "when_not_to_use": [
            "General-purpose applications",
            "Multi-domain requirements",
            "Quick generic solutions",
            "No domain expertise available"
        ]
    },
    "hyde_rag": {
        "id": "hyde_rag",
        "name": "HyDE RAG (Hypothetical Document Embeddings)",
        "description": "RAG system using hypothetical document embeddings for guided retrieval with better recall and answer quality",
        "complexity": "high",
        "best_for": [
            "Complex queries with implicit meanings",
            "Research assistance in niche fields",
            "Improved recall requirements",
            "Better answer quality needs"
        ],
        "pros": [
            "Better recall",
            "Improved answer quality",
            "Handles implicit queries",
            "Enhanced retrieval"
        ],
        "cons": [
            "Complex implementation",
            "Requires additional LLM calls",
            "Higher latency",
            "More computational cost"
        ],
        "use_cases": ["question_answering", "analysis", "search"],
        "latency": "near_real_time",
        "accuracy": "high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex", "haystack"],
        "tooling_examples": ["Custom Implementations with Transformers", "Haystack Pipelines", "LangChain"],
        "when_to_use": [
            "Complex queries with implicit meanings",
            "Research assistance in niche fields",
            "Improved recall requirements",
            "Better answer quality needs"
        ],
        "when_not_to_use": [
            "Simple explicit queries",
            "Real-time latency critical",
            "Cost-sensitive applications",
            "Standard retrieval sufficient"
        ],
        "unique_capabilities": [
            "Generates hypothetical answer documents before retrieval",
            "Uses hypothetical embeddings to guide search",
            "Two-stage process: hypothesis generation then retrieval",
            "Better handles queries where exact keywords don't exist in corpus",
            "Improves recall for implicit or abstract queries"
        ],
        "unique_identifiers": {
            "uses_hypothetical_documents": True,
            "two_stage_retrieval": True,
            "query_expansion_method": "hypothetical_embeddings",
            "retrieval_strategy": "hypothesis_guided",
            "special_feature": "implicit_query_handling"
        }
    },
    "recursive_multistep_rag": {
        "id": "recursive_multistep_rag",
        "name": "Recursive / Multi-Step RAG",
        "description": "Multiple rounds of retrieval and generation for enhanced reasoning and greater understanding",
        "complexity": "very_high",
        "best_for": [
            "Analytical and problem-solving tasks",
            "Dialogue systems with multi-turn interactions",
            "Complex reasoning requirements",
            "Deep understanding needed"
        ],
        "pros": [
            "Enhanced reasoning",
            "Greater understanding",
            "Multi-step problem solving",
            "Iterative refinement"
        ],
        "cons": [
            "Very high latency",
            "Multiple LLM calls",
            "Complex architecture",
            "High computational cost"
        ],
        "use_cases": ["analysis", "agentic_tasks", "conversational"],
        "latency": "batch",
        "accuracy": "very_high",
        "scalability": "medium",
        "framework_support": ["langchain", "llamaindex"],
        "tooling_examples": ["LangChain's Chains and Agents", "DeepMind's AlphaCode Framework", "Custom Multi-Step Pipelines"],
        "when_to_use": [
            "Analytical and problem-solving tasks",
            "Dialogue systems with multi-turn interactions",
            "Complex reasoning requirements",
            "Deep understanding needed"
        ],
        "when_not_to_use": [
            "Simple queries",
            "Real-time requirements",
            "Single-step sufficient",
            "Cost-sensitive applications"
        ]
    }
}


def get_all_rag_systems() -> List[Dict[str, Any]]:
    """Get all RAG system profiles"""
    return list(RAG_PROFILES.values())


def get_rag_system(rag_id: str) -> Dict[str, Any]:
    """Get a specific RAG system profile"""
    if rag_id not in RAG_PROFILES:
        raise ValueError(f"RAG system '{rag_id}' not found")
    return RAG_PROFILES[rag_id]


def get_rag_systems_by_use_case(use_case: str) -> List[Dict[str, Any]]:
    """Get RAG systems suitable for a specific use case"""
    return [
        profile for profile in RAG_PROFILES.values()
        if use_case in profile.get("use_cases", [])
    ]
