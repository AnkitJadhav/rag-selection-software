"""
Code Generator Service
Generates framework-specific code templates for RAG systems
"""
from typing import List, Dict, Any
from app.schemas.recommendations import CodeTemplate
from config.llm_config import get_llm_client


class CodeGenerator:
    """Generates code templates for different RAG systems and frameworks"""
    
    def __init__(self):
        # LLM client is optional - templates are static, but client available for future enhancements
        try:
            self.llm_client = get_llm_client()
        except Exception:
            # If LLM client not configured, templates can still be generated
            self.llm_client = None
    
    def generate_code_templates(
        self, 
        rag_system_id: str, 
        frameworks: List[str] = None
    ) -> List[CodeTemplate]:
        """Generate code templates for a RAG system"""
        if frameworks is None:
            frameworks = ["langchain", "llamaindex", "vanilla"]
        
        templates = []
        for framework in frameworks:
            template = self._generate_template(rag_system_id, framework)
            if template:
                templates.append(template)
        
        return templates
    
    def _generate_template(self, rag_system_id: str, framework: str) -> CodeTemplate:
        """Generate a single code template"""
        if framework == "langchain":
            return self._generate_langchain_template(rag_system_id)
        elif framework == "llamaindex":
            return self._generate_llamaindex_template(rag_system_id)
        elif framework == "vanilla":
            return self._generate_vanilla_template(rag_system_id)
        elif framework == "haystack":
            return self._generate_haystack_template(rag_system_id)
        else:
            return None
    
    def _generate_langchain_template(self, rag_system_id: str) -> CodeTemplate:
        """Generate LangChain template"""
        base_code = self._get_base_langchain_code(rag_system_id)
        
        return CodeTemplate(
            framework="langchain",
            language="python",
            code=base_code,
            dependencies=[
                "langchain",
                "langchain-openai",
                "langchain-community",
                "chromadb",
                "openai",
                "python-dotenv"
            ],
            setup_instructions="""
1. Install dependencies: pip install langchain langchain-openai langchain-community chromadb openai python-dotenv
2. Set OPENROUTER_API_KEY in your .env file
3. Set OPENROUTER_MODEL in your .env file (e.g., openai/gpt-4-turbo-preview)
4. Update the vector store path and document loader as needed
5. Run the script
            """
        )
    
    def _generate_llamaindex_template(self, rag_system_id: str) -> CodeTemplate:
        """Generate LlamaIndex template"""
        base_code = self._get_base_llamaindex_code(rag_system_id)
        
        return CodeTemplate(
            framework="llamaindex",
            language="python",
            code=base_code,
            dependencies=[
                "llama-index",
                "llama-index-embeddings-openai",
                "llama-index-llms-openai",
                "chromadb",
                "openai",
                "python-dotenv"
            ],
            setup_instructions="""
1. Install dependencies: pip install llama-index llama-index-embeddings-openai llama-index-llms-openai chromadb openai python-dotenv
2. Set OPENROUTER_API_KEY in your .env file
3. Set OPENROUTER_MODEL in your .env file
4. Update the data directory path
5. Run the script
            """
        )
    
    def _generate_vanilla_template(self, rag_system_id: str) -> CodeTemplate:
        """Generate vanilla Python template"""
        base_code = self._get_base_vanilla_code(rag_system_id)
        
        return CodeTemplate(
            framework="vanilla",
            language="python",
            code=base_code,
            dependencies=[
                "openai",
                "chromadb",
                "sentence-transformers",
                "python-dotenv"
            ],
            setup_instructions="""
1. Install dependencies: pip install openai chromadb sentence-transformers python-dotenv
2. Set OPENROUTER_API_KEY in your .env file
3. Set OPENROUTER_MODEL in your .env file
4. Update paths and configurations
5. Run the script
            """
        )
    
    def _generate_haystack_template(self, rag_system_id: str) -> CodeTemplate:
        """Generate Haystack template"""
        base_code = self._get_base_haystack_code(rag_system_id)
        
        return CodeTemplate(
            framework="haystack",
            language="python",
            code=base_code,
            dependencies=[
                "haystack-ai",
                "openai",
                "python-dotenv"
            ],
            setup_instructions="""
1. Install dependencies: pip install haystack-ai openai python-dotenv
2. Set OPENROUTER_API_KEY in your .env file
3. Set OPENROUTER_MODEL in your .env file
4. Configure document store
5. Run the script
            """
        )
    
    def _get_base_langchain_code(self, rag_system_id: str) -> str:
        """Get base LangChain code for a RAG system"""
        if rag_system_id == "basic_rag":
            return """import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

load_dotenv()

# Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# Initialize LLM with OpenRouter
llm = ChatOpenAI(
    model=OPENROUTER_MODEL,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1",
    temperature=0
)

# Initialize embeddings
embeddings = OpenAIEmbeddings(
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)

# Load documents
loader = DirectoryLoader('./data', glob="**/*.txt", loader_cls=TextLoader)
documents = loader.load()

# Split documents
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(documents)

# Create vector store
vectorstore = Chroma.from_documents(documents=texts, embedding=embeddings, persist_directory="./chroma_db")

# Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# Create QA chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True
)

# Query
query = "What is the main topic?"
result = qa_chain.invoke({"query": query})
print(result["result"])
"""
        elif rag_system_id == "advanced_rag":
            return """import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import LLMChainExtractor
from langchain.prompts import PromptTemplate

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

llm = ChatOpenAI(
    model=OPENROUTER_MODEL,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1",
    temperature=0
)

embeddings = OpenAIEmbeddings(
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)

# Load and split documents
loader = DirectoryLoader('./data', glob="**/*.txt", loader_cls=TextLoader)
documents = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(documents)

# Create vector store
vectorstore = Chroma.from_documents(documents=texts, embedding=embeddings, persist_directory="./chroma_db")
base_retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# Add compression/reranking
compressor = LLMChainExtractor.from_llm(llm)
compression_retriever = ContextualCompressionRetriever(
    base_compressor=compressor,
    base_retriever=base_retriever
)

# Create QA chain with compression
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=compression_retriever,
    return_source_documents=True
)

query = "What is the main topic?"
result = qa_chain.invoke({"query": query})
print(result["result"])
"""
        else:
            # Generic template for other RAG systems
            return f"""import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# Initialize LLM and embeddings with OpenRouter
llm = ChatOpenAI(
    model=OPENROUTER_MODEL,
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)

embeddings = OpenAIEmbeddings(
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1"
)

# TODO: Implement {rag_system_id} specific logic
# This is a template - customize based on your RAG system requirements
"""
    
    def _get_base_llamaindex_code(self, rag_system_id: str) -> str:
        """Get base LlamaIndex code"""
        if rag_system_id == "basic_rag":
            return """import os
from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI
from llama_index.core.node_parser import SimpleNodeParser

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# Configure settings
Settings.llm = OpenAI(
    api_key=OPENROUTER_API_KEY,
    api_base="https://openrouter.ai/api/v1",
    model=OPENROUTER_MODEL,
    temperature=0
)

Settings.embed_model = OpenAIEmbedding(
    api_key=OPENROUTER_API_KEY,
    api_base="https://openrouter.ai/api/v1"
)

# Load documents
documents = SimpleDirectoryReader("./data").load_data()

# Create index
index = VectorStoreIndex.from_documents(documents)

# Create query engine
query_engine = index.as_query_engine()

# Query
response = query_engine.query("What is the main topic?")
print(response)
"""
        else:
            return f"""import os
from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# TODO: Implement {rag_system_id} with LlamaIndex
# Customize based on your specific RAG system requirements
"""
    
    def _get_base_vanilla_code(self, rag_system_id: str) -> str:
        """Get base vanilla Python code"""
        return """import os
from dotenv import load_dotenv
from openai import OpenAI
import chromadb
from sentence_transformers import SentenceTransformer

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# Initialize OpenRouter client
client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

# Initialize embeddings
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

# Initialize ChromaDB
chroma_client = chromadb.Client()
collection = chroma_client.create_collection("documents")

# Load and process documents
def load_documents(path):
    # TODO: Implement document loading
    pass

def chunk_documents(documents, chunk_size=1000, overlap=200):
    # TODO: Implement chunking
    pass

def embed_and_store(chunks):
    for chunk in chunks:
        embedding = embed_model.encode(chunk).tolist()
        collection.add(
            embeddings=[embedding],
            documents=[chunk],
            ids=[f"doc_{i}"]
        )

def query(query_text, k=3):
    # Embed query
    query_embedding = embed_model.encode(query_text).tolist()
    
    # Retrieve similar documents
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )
    
    # Generate response with OpenRouter
    context = "\\n".join(results['documents'][0])
    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=[
            {"role": "system", "content": "Answer based on the context provided."},
            {"role": "user", "content": f"Context: {context}\\n\\nQuestion: {query_text}"}
        ]
    )
    
    return response.choices[0].message.content

# Usage
# documents = load_documents("./data")
# chunks = chunk_documents(documents)
# embed_and_store(chunks)
# answer = query("What is the main topic?")
# print(answer)
"""
    
    def _get_base_haystack_code(self, rag_system_id: str) -> str:
        """Get base Haystack code"""
        return """import os
from dotenv import load_dotenv
from haystack import Pipeline
from haystack.components.builders import PromptBuilder
from haystack.components.generators import OpenAIGenerator
from haystack.components.retrievers import InMemoryEmbeddingRetriever
from haystack.document_stores import InMemoryDocumentStore

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4-turbo-preview")

# TODO: Implement Haystack pipeline for RAG
# Configure OpenRouter API endpoint
# Set up document store and retriever
# Create pipeline with retriever and generator
"""
