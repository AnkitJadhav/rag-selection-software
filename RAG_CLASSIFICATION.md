# RAG System Classification

This document shows the complete classification of RAG systems based on the 16 standard types plus additional advanced variants.

## All 16 Standard RAG Types (From Classification)

✅ **All 16 standard types are implemented and classified:**

1. **Standard RAG** (`standard_rag`) - Basic retrieval and generation integration with RAG-Sequence and RAG-Token variants
2. **Agentic RAG** (`agentic_rag`) - Autonomous agents with tool use and dynamic retrieval
3. **Graph RAG** (`graph_rag`) - Knowledge graphs and relational reasoning
4. **Modular RAG** (`modular_rag`) - Independent modules for retrieval, reasoning, and generation
5. **Memory-Augmented RAG** (`memory_augmented_rag`) - External memory storage and retrieval
6. **Multi-Modal RAG** (`multimodal_rag`) - Cross-modal retrieval (text, images, audio, video)
7. **Federated RAG** (`federated_rag`) - Decentralized data sources with privacy-preserving
8. **Streaming RAG** (`streaming_rag`) - Real-time data retrieval and generation
9. **ODQA RAG** (`odqa_rag`) - Open-Domain Question Answering with broad knowledge base
10. **Contextual Retrieval RAG** (`contextual_retrieval_rag`) - Context-aware retrieval using conversation history
11. **Knowledge-Enhanced RAG** (`knowledge_enhanced_rag`) - Integration of structured knowledge bases
12. **Domain-Specific RAG** (`domain_specific_rag`) - Customized for specific industries or fields
13. **Hybrid RAG** (`hybrid_rag`) - Combining multiple retrieval approaches
14. **Self-RAG** (`self_rag`) - Self-reflection mechanisms and iterative refinement
15. **HyDE RAG** (`hyde_rag`) - Hypothetical Document Embeddings for guided retrieval
16. **Recursive/Multi-Step RAG** (`recursive_multistep_rag`) - Multiple rounds of retrieval and generation

## Additional Advanced RAG Types

The system also includes these additional advanced variants:

- **Advanced RAG** (`advanced_rag`) - Enhanced with reranking, query expansion, and hybrid search
- **Corrective RAG** (`corrective_rag`) - Error detection and automatic correction
- **Adaptive RAG** (`adaptive_rag`) - Dynamic routing based on query complexity
- **Parent-Child RAG** (`parent_child_rag`) - Hierarchical document chunks
- **Sentence Window RAG** (`sentence_window_rag`) - Context-aware sentence-level retrieval
- **Basic RAG** (`basic_rag`) - Alias for Standard RAG (for backward compatibility)

## Classification Features

Each RAG system profile includes:

- **ID & Name**: Unique identifier and display name
- **Description**: Detailed explanation of the system
- **Complexity**: Low, Medium, High, or Very High
- **Best For**: Primary use cases
- **Pros & Cons**: Advantages and limitations
- **Use Cases**: Supported application types
- **Latency**: Real-time, Near-real-time, Batch, or Flexible
- **Accuracy**: Low, Medium, High, or Very High
- **Scalability**: Low, Medium, or High
- **Framework Support**: LangChain, LlamaIndex, Haystack, Vanilla
- **Tooling Examples**: Specific tools and libraries (from classification)
- **When to Use**: Specific scenarios
- **When Not to Use**: Limitations and constraints

## Total Count

- **Standard Types**: 16
- **Additional Types**: 6
- **Total RAG Systems**: 22

All systems are fully integrated into the recommendation engine and can be recommended based on user requirements.

## Usage

All RAG types are available through the API:

- `GET /api/v1/rag-systems` - List all RAG systems
- `GET /api/v1/rag-systems/{id}` - Get specific RAG system details
- `POST /api/v1/recommend` - Get recommendations based on requirements
