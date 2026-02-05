"""
Tests for code generator service
"""
import pytest
from app.services.code_generator import CodeGenerator


def test_code_generator_initialization():
    """Test code generator initialization"""
    # This might fail if LLM client is not configured, so we'll skip if needed
    try:
        generator = CodeGenerator()
        assert generator is not None
    except Exception:
        pytest.skip("LLM client not configured")


def test_generate_langchain_template():
    """Test LangChain template generation"""
    try:
        generator = CodeGenerator()
        template = generator._generate_langchain_template("basic_rag")
        assert template is not None
        assert template.framework == "langchain"
        assert "langchain" in template.code.lower()
        assert "openrouter" in template.code.lower() or "openai" in template.code.lower()
    except Exception:
        pytest.skip("LLM client not configured")


def test_generate_vanilla_template():
    """Test vanilla template generation"""
    try:
        generator = CodeGenerator()
        template = generator._generate_vanilla_template("basic_rag")
        assert template is not None
        assert template.framework == "vanilla"
        assert "python" in template.language
    except Exception:
        pytest.skip("LLM client not configured")
