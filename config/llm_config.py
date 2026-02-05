"""
LLM Client Abstraction Layer
Supports OpenRouter (current), with extensibility for OpenAI and Anthropic
"""
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import os
from openai import OpenAI
from pydantic_settings import BaseSettings


class LLMSettings(BaseSettings):
    """LLM configuration settings"""
    openrouter_api_key: Optional[str] = None
    openrouter_model: str = "openai/gpt-4-turbo-preview"
    llm_provider: str = "openrouter"  # openrouter, openai, anthropic
    
    class Config:
        env_file = ".env"
        env_prefix = ""


class LLMClient(ABC):
    """Abstract base class for LLM clients"""
    
    @abstractmethod
    def generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Generate a response from the LLM"""
        pass
    
    @abstractmethod
    def get_model_name(self) -> str:
        """Get the model name being used"""
        pass


class OpenRouterClient(LLMClient):
    """OpenRouter API client implementation"""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        # OpenRouter uses OpenAI-compatible API
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Generate response using OpenRouter API"""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            **kwargs
        )
        return response.choices[0].message.content
    
    def get_model_name(self) -> str:
        """Get the OpenRouter model name"""
        return self.model


class OpenAIClient(LLMClient):
    """OpenAI API client implementation (for future use)"""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self.client = OpenAI(api_key=api_key)
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Generate response using OpenAI API"""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            **kwargs
        )
        return response.choices[0].message.content
    
    def get_model_name(self) -> str:
        """Get the OpenAI model name"""
        return self.model


class AnthropicClient(LLMClient):
    """Anthropic Claude API client implementation (for future use)"""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        # Note: Would need anthropic SDK here
        # from anthropic import Anthropic
        # self.client = Anthropic(api_key=api_key)
        # For now, raise error only when trying to use
        pass
    
    def generate(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Generate response using Anthropic API"""
        raise NotImplementedError(
            "Anthropic client not yet implemented. "
            "Install anthropic SDK and implement the client."
        )
    
    def get_model_name(self) -> str:
        """Get the Anthropic model name"""
        return self.model


class LLMClientFactory:
    """Factory for creating LLM clients based on configuration"""
    
    @staticmethod
    def create_client(settings: Optional[LLMSettings] = None) -> LLMClient:
        """Create an LLM client based on settings"""
        if settings is None:
            settings = LLMSettings()
        
        provider = settings.llm_provider.lower()
        
        if provider == "openrouter":
            if not settings.openrouter_api_key:
                raise ValueError("OPENROUTER_API_KEY is required")
            return OpenRouterClient(
                api_key=settings.openrouter_api_key,
                model=settings.openrouter_model
            )
        elif provider == "openai":
            openai_key = os.getenv("OPENAI_API_KEY")
            openai_model = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
            if not openai_key:
                raise ValueError("OPENAI_API_KEY is required")
            return OpenAIClient(api_key=openai_key, model=openai_model)
        elif provider == "anthropic":
            anthropic_key = os.getenv("ANTHROPIC_API_KEY")
            anthropic_model = os.getenv("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
            if not anthropic_key:
                raise ValueError("ANTHROPIC_API_KEY is required")
            return AnthropicClient(api_key=anthropic_key, model=anthropic_model)
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")


# Global client instance (lazy initialization)
_llm_client: Optional[LLMClient] = None


def get_llm_client() -> LLMClient:
    """Get or create the global LLM client instance"""
    global _llm_client
    if _llm_client is None:
        settings = LLMSettings()
        _llm_client = LLMClientFactory.create_client(settings)
    return _llm_client
