# RAG System Use Case Guide

## Quick Reference: Which RAG for Which Use Case?

### 📊 By Primary Use Case

#### **Question Answering**
- **Standard RAG** - General Q&A, simple queries
- **ODQA RAG** - Open-domain, diverse questions
- **Contextual Retrieval RAG** - Multi-turn conversations
- **Hybrid RAG** - Complex Q&A with mixed query types
- **Advanced RAG** - Production Q&A with high accuracy

#### **Conversational AI / Chatbots**
- **Contextual Retrieval RAG** - Maintains conversation context
- **Memory-Augmented RAG** - Long-term user memory
- **Recursive/Multi-Step RAG** - Multi-turn dialogues
- **Adaptive RAG** - Handles simple and complex queries

#### **Analysis & Research**
- **Self-RAG** - High accuracy analysis
- **Knowledge-Enhanced RAG** - Factual accuracy critical
- **Graph RAG** - Relationship analysis
- **Recursive/Multi-Step RAG** - Deep analytical tasks
- **HyDE RAG** - Complex queries with implicit meanings

#### **Domain-Specific Applications**
- **Domain-Specific RAG** - Legal, medical, financial
- **Knowledge-Enhanced RAG** - Structured knowledge bases
- **Graph RAG** - Expert systems
- **Corrective RAG** - Error-sensitive domains

#### **Real-Time / Streaming Data**
- **Streaming RAG** - Live data feeds
- **Standard RAG** - Fast response times
- **Adaptive RAG** - Mixed latency needs

#### **Multi-Modal Content**
- **Multi-Modal RAG** - Images, video, audio
- **Hybrid RAG** - Mixed content types

#### **Privacy & Security**
- **Federated RAG** - Decentralized, privacy-preserving
- **Domain-Specific RAG** - Compliance requirements

#### **Complex Reasoning**
- **Agentic RAG** - Multi-step reasoning, tool use
- **Recursive/Multi-Step RAG** - Iterative problem solving
- **Self-RAG** - Self-reflection and refinement

#### **Structured Data / Knowledge Graphs**
- **Graph RAG** - Entity relationships
- **Knowledge-Enhanced RAG** - Structured knowledge bases
- **Hybrid RAG** - Mixed structured/unstructured

#### **Large-Scale / Enterprise**
- **Modular RAG** - Scalable, composable
- **Hybrid RAG** - Production systems
- **Advanced RAG** - Enterprise applications

### 🎯 By Data Type

| Data Type | Best RAG Systems |
|-----------|----------------|
| **Text Only** | Standard, Advanced, Self-RAG, Hybrid |
| **Structured** | Graph RAG, Knowledge-Enhanced |
| **Multi-Modal** | Multi-Modal RAG |
| **Graph/Relationships** | Graph RAG, Knowledge-Enhanced |
| **Mixed** | Hybrid RAG, Modular RAG |

### ⚡ By Latency Requirement

| Latency | Best RAG Systems |
|---------|----------------|
| **Real-time (<1s)** | Standard RAG, Streaming RAG |
| **Near Real-time (1-5s)** | Advanced RAG, Hybrid RAG, Adaptive RAG |
| **Batch (>5s)** | Self-RAG, Corrective RAG, Recursive RAG |

### 🎯 By Accuracy Priority

| Priority | Best RAG Systems |
|----------|----------------|
| **High** | Self-RAG, Corrective RAG, Knowledge-Enhanced |
| **Medium** | Advanced RAG, Hybrid RAG, Graph RAG |
| **Low** | Standard RAG, Streaming RAG |

### 💰 By Budget

| Budget | Best RAG Systems |
|--------|----------------|
| **Open Source** | Standard, Basic, Modular |
| **Cloud APIs** | Advanced, Hybrid, Multi-Modal |
| **Self-Hosted** | Modular, Graph, Domain-Specific |
| **Mixed** | Adaptive, Hybrid |

### 🏢 By Industry/Domain

| Industry | Recommended RAG |
|----------|----------------|
| **Healthcare** | Domain-Specific, Federated, Knowledge-Enhanced |
| **Legal** | Domain-Specific, Knowledge-Enhanced, Corrective |
| **Finance** | Domain-Specific, Knowledge-Enhanced, Streaming |
| **Education** | Knowledge-Enhanced, Self-RAG, Contextual |
| **E-commerce** | Multi-Modal, Hybrid, Advanced |
| **Research** | Graph RAG, Knowledge-Enhanced, Recursive |
| **Customer Support** | Contextual Retrieval, Memory-Augmented, Adaptive |

### 🔧 By Complexity Tolerance

| Tolerance | Best RAG Systems |
|-----------|----------------|
| **Low** | Standard RAG, Basic RAG |
| **Medium** | Advanced RAG, Hybrid RAG, Adaptive RAG |
| **High** | Modular RAG, Agentic RAG, Recursive RAG |

### 📈 By Data Volume

| Volume | Best RAG Systems |
|--------|----------------|
| **Small (<1GB)** | Standard, Basic, Self-RAG |
| **Medium (1-100GB)** | Advanced, Hybrid, Adaptive |
| **Large (100GB-1TB)** | Modular, Hybrid, Graph |
| **Enterprise (>1TB)** | Modular, Hybrid, Federated |

### 🎨 Special Requirements

| Requirement | Best RAG Systems |
|-------------|----------------|
| **Privacy-Preserving** | Federated RAG |
| **Real-Time Updates** | Streaming RAG |
| **Long-Term Memory** | Memory-Augmented RAG |
| **Multi-Step Reasoning** | Agentic RAG, Recursive RAG |
| **Error Correction** | Corrective RAG, Self-RAG |
| **Custom Components** | Modular RAG |
| **Tool Integration** | Agentic RAG |

## Decision Tree

```
Start
  │
  ├─ Need Real-Time? → Streaming RAG or Standard RAG
  │
  ├─ Multi-Modal Data? → Multi-Modal RAG
  │
  ├─ Privacy Critical? → Federated RAG
  │
  ├─ Domain-Specific? → Domain-Specific RAG or Knowledge-Enhanced RAG
  │
  ├─ Need Relationships? → Graph RAG
  │
  ├─ Complex Reasoning? → Agentic RAG or Recursive RAG
  │
  ├─ High Accuracy? → Self-RAG or Corrective RAG
  │
  ├─ Conversation Context? → Contextual Retrieval or Memory-Augmented
  │
  ├─ Mixed Requirements? → Hybrid RAG or Adaptive RAG
  │
  └─ General Purpose? → Standard RAG or Advanced RAG
```

## Quick Selection Guide

**For beginners**: Start with Standard RAG or Basic RAG

**For production**: Use Advanced RAG or Hybrid RAG

**For research**: Use Graph RAG, Knowledge-Enhanced, or Recursive RAG

**For conversations**: Use Contextual Retrieval or Memory-Augmented RAG

**For accuracy**: Use Self-RAG or Corrective RAG

**For flexibility**: Use Modular RAG

**For real-time**: Use Streaming RAG or Standard RAG

**For privacy**: Use Federated RAG

**For multi-modal**: Use Multi-Modal RAG

**For complex tasks**: Use Agentic RAG or Recursive RAG
