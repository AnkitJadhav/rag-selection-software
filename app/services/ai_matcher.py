"""
AI-Powered Semantic RAG Matcher
Uses LLM to understand requirements and match to RAG capabilities semantically
"""
from typing import List, Dict, Any, Tuple
from app.schemas.requirements import UserRequirements
from app.data.rag_profiles import RAG_PROFILES, get_all_rag_systems
from config.llm_config import get_llm_client


class AISemanticMatcher:
    """Uses AI to semantically match requirements to RAG systems"""
    
    def __init__(self):
        self.llm_client = None
        try:
            self.llm_client = get_llm_client()
        except Exception:
            # Will work without LLM, but with reduced accuracy
            pass
    
    def get_semantic_scores(
        self, 
        requirements: UserRequirements,
        rag_profiles: List[Dict[str, Any]]
    ) -> List[Tuple[str, float]]:
        """
        Use AI to semantically match requirements to RAG systems
        Returns list of (rag_id, semantic_score) tuples
        """
        if not self.llm_client:
            # Fallback: return neutral scores if LLM not available
            return [(profile["id"], 0.5) for profile in rag_profiles]
        
        # Build requirement description
        req_description = self._build_requirement_description(requirements)
        
        # Get semantic scores for each RAG
        scores = []
        for profile in rag_profiles:
            score = self._semantic_match(req_description, profile)
            scores.append((profile["id"], score))
        
        return scores
    
    def _build_requirement_description(self, requirements: UserRequirements) -> str:
        """Build a natural language description of requirements"""
        desc_parts = []
        
        # Use cases
        use_cases = requirements.use_case if isinstance(requirements.use_case, list) else [requirements.use_case]
        desc_parts.append(f"Use cases: {', '.join(use_cases)}")
        
        # Data
        data_types = requirements.data_type if isinstance(requirements.data_type, list) else [requirements.data_type]
        desc_parts.append(f"Data types: {', '.join(data_types)}")
        desc_parts.append(f"Data volume: {requirements.data_volume}")
        
        # Performance
        latencies = requirements.latency_requirement if isinstance(requirements.latency_requirement, list) else [requirements.latency_requirement]
        accuracies = requirements.accuracy_priority if isinstance(requirements.accuracy_priority, list) else [requirements.accuracy_priority]
        desc_parts.append(f"Latency needs: {', '.join(latencies)}")
        desc_parts.append(f"Accuracy priority: {', '.join(accuracies)}")
        
        # Industry
        if requirements.industry:
            industries = requirements.industry if isinstance(requirements.industry, list) else [requirements.industry]
            desc_parts.append(f"Industries: {', '.join(industries)}")
        
        # Special features
        if requirements.special_features:
            features = requirements.special_features if isinstance(requirements.special_features, list) else [requirements.special_features]
            desc_parts.append(f"Special needs: {', '.join(features)}")
        
        # Query complexity
        if requirements.query_complexity:
            complexities = requirements.query_complexity if isinstance(requirements.query_complexity, list) else [requirements.query_complexity]
            desc_parts.append(f"Query types: {', '.join(complexities)}")
        
        # Retrieval strategy
        if requirements.retrieval_strategy:
            strategies = requirements.retrieval_strategy if isinstance(requirements.retrieval_strategy, list) else [requirements.retrieval_strategy]
            desc_parts.append(f"Retrieval approach: {', '.join(strategies)}")
        
        # Domain scope
        if requirements.domain_scope:
            desc_parts.append(f"Domain scope: {requirements.domain_scope}")
        
        # Data sources
        if requirements.data_sources:
            sources = requirements.data_sources if isinstance(requirements.data_sources, list) else [requirements.data_sources]
            desc_parts.append(f"Data sources: {', '.join(sources)}")
        
        # Special requirements text
        if requirements.special_requirements:
            desc_parts.append(f"Additional requirements: {requirements.special_requirements}")
        
        return ". ".join(desc_parts)
    
    def _semantic_match(self, requirements: str, profile: Dict[str, Any]) -> float:
        """Use AI to semantically match requirements to a RAG profile"""
        if not self.llm_client:
            return 0.5
        
        # Build RAG profile description with unique capabilities
        rag_description = self._build_rag_description(profile)
        
        # Create prompt for semantic matching
        system_prompt = """You are an expert in RAG (Retrieval-Augmented Generation) systems. 
Your task is to accurately match user requirements to the most suitable RAG system based on their unique characteristics and capabilities."""
        
        prompt = f"""User Requirements:
{requirements}

RAG System Profile:
{rag_description}

Rate how well this RAG system matches the user's requirements on a scale of 0.0 to 1.0, where:
- 1.0 = Perfect match, exactly what they need
- 0.8-0.9 = Very good match, highly recommended
- 0.6-0.7 = Good match, suitable option
- 0.4-0.5 = Partial match, might work but not ideal
- 0.0-0.3 = Poor match, not recommended

Pay special attention to:
- The RAG's UNIQUE capabilities and how they match requirements
- Whether the RAG's specific strengths align with user needs
- Whether the RAG's limitations are acceptable for the use case
- The specific technical approach and if it fits the requirements

Respond with ONLY a number between 0.0 and 1.0, nothing else. No explanation, just the number."""
        
        try:
            response = self.llm_client.generate(prompt, system_prompt=system_prompt, temperature=0.1)
            # Extract number from response
            import re
            # Match various number formats
            match = re.search(r'\b(0?\.\d+|1\.0|1\.00|0\.\d+)\b', response.strip())
            if match:
                score = float(match.group())
                return min(1.0, max(0.0, score))
            # Fallback: try to find any number
            match = re.search(r'\d+\.?\d*', response.strip())
            if match:
                score = float(match.group())
                # Normalize if > 1
                if score > 1.0:
                    score = score / 100.0 if score <= 100 else 1.0
                return min(1.0, max(0.0, score))
            return 0.5
        except Exception as e:
            # Log error but don't break
            print(f"AI matching error for {profile.get('id', 'unknown')}: {e}")
            return 0.5
    
    def _build_rag_description(self, profile: Dict[str, Any]) -> str:
        """Build comprehensive description of RAG system with unique capabilities"""
        desc_parts = []
        
        desc_parts.append(f"Name: {profile['name']}")
        desc_parts.append(f"Description: {profile['description']}")
        desc_parts.append(f"Complexity: {profile.get('complexity', 'medium')}")
        
        # Emphasize unique capabilities
        if profile.get('unique_capabilities'):
            desc_parts.append(f"UNIQUE CAPABILITIES: {', '.join(profile['unique_capabilities'])}")
        
        if profile.get('unique_identifiers'):
            unique_ids = profile['unique_identifiers']
            unique_str = ", ".join([f"{k}: {v}" for k, v in unique_ids.items()])
            desc_parts.append(f"UNIQUE IDENTIFIERS: {unique_str}")
        
        desc_parts.append(f"Best for: {', '.join(profile.get('best_for', []))}")
        desc_parts.append(f"Pros: {', '.join(profile.get('pros', []))}")
        desc_parts.append(f"Cons: {', '.join(profile.get('cons', []))}")
        desc_parts.append(f"Use cases: {', '.join(profile.get('use_cases', []))}")
        desc_parts.append(f"Latency: {profile.get('latency', 'near_real_time')}")
        desc_parts.append(f"Accuracy: {profile.get('accuracy', 'medium')}")
        desc_parts.append(f"Scalability: {profile.get('scalability', 'medium')}")
        
        if profile.get('when_to_use'):
            desc_parts.append(f"When to use: {', '.join(profile['when_to_use'])}")
        if profile.get('when_not_to_use'):
            desc_parts.append(f"When NOT to use: {', '.join(profile['when_not_to_use'])}")
        
        return "\n".join(desc_parts)
