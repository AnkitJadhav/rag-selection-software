"""
RAG System Recommender Service
Decision engine that scores and ranks RAG systems based on user requirements
Improved with diversity scoring, multi-select support, and AI-powered semantic matching
"""
from typing import List, Dict, Any, Tuple, Set
from app.schemas.requirements import UserRequirements
from app.data.rag_profiles import RAG_PROFILES, get_all_rag_systems
from app.services.ai_matcher import AISemanticMatcher


class RAGRecommender:
    """Recommends RAG systems based on user requirements with diversity and AI matching"""
    
    def __init__(self):
        self.rag_profiles = RAG_PROFILES
        self.ai_matcher = AISemanticMatcher()
        self.use_ai_matching = True  # Enable AI-powered semantic matching
    
    def recommend(self, requirements: UserRequirements) -> List[Tuple[str, float, Dict[str, Any]]]:
        """
        Recommend RAG systems based on requirements
        Uses hybrid approach: rule-based scoring + AI semantic matching
        Returns: List of (rag_id, score, explanation) tuples, sorted by score
        """
        scores = []
        all_profiles = list(self.rag_profiles.values())
        
        # Get AI semantic scores
        ai_scores = {}
        if self.use_ai_matching:
            try:
                semantic_results = self.ai_matcher.get_semantic_scores(requirements, all_profiles)
                ai_scores = {rag_id: score for rag_id, score in semantic_results}
            except Exception:
                # If AI matching fails, continue with rule-based only
                pass
        
        # Score each RAG system
        for rag_id, profile in self.rag_profiles.items():
            rule_score, explanation = self._score_rag_system(profile, requirements)
            
            # Combine rule-based and AI scores (weighted average)
            ai_score = ai_scores.get(rag_id, rule_score)
            
            # Hybrid scoring: 60% AI semantic, 40% rule-based
            # AI is better at understanding nuanced requirements
            final_score = (ai_score * 0.6) + (rule_score * 0.4)
            
            # Add AI insight to explanation
            if ai_score > rule_score + 0.1:
                explanation["why_recommended"].append(
                    "AI analysis indicates strong semantic match with your requirements"
                )
            
            scores.append((rag_id, final_score, explanation))
        
        # Sort by score (descending)
        scores.sort(key=lambda x: x[1], reverse=True)
        
        return scores
    
    def get_top_recommendations(
        self, 
        requirements: UserRequirements, 
        top_n: int = 5,
        ensure_diversity: bool = True
    ) -> List[Tuple[str, float, Dict[str, Any]]]:
        """
        Get top N recommendations with diversity
        """
        all_recommendations = self.recommend(requirements)
        
        if not ensure_diversity or len(all_recommendations) <= top_n:
            return all_recommendations[:top_n]
        
        # Diversity-based selection
        selected = []
        used_complexities: Set[str] = set()
        used_categories: Set[str] = set()
        
        # Category mapping for diversity
        category_map = {
            "standard_rag": "basic",
            "basic_rag": "basic",
            "advanced_rag": "enhanced",
            "self_rag": "reflective",
            "corrective_rag": "reflective",
            "adaptive_rag": "adaptive",
            "modular_rag": "modular",
            "agentic_rag": "agentic",
            "graph_rag": "structured",
            "multimodal_rag": "multimodal",
            "parent_child_rag": "hierarchical",
            "sentence_window_rag": "contextual",
            "hybrid_rag": "hybrid",
            "memory_augmented_rag": "memory",
            "federated_rag": "privacy",
            "streaming_rag": "realtime",
            "odqa_rag": "general",
            "contextual_retrieval_rag": "conversational",
            "knowledge_enhanced_rag": "knowledge",
            "domain_specific_rag": "domain",
            "hyde_rag": "advanced",
            "recursive_multistep_rag": "iterative"
        }
        
        # First pass: Select top diverse recommendations
        for rag_id, score, explanation in all_recommendations:
            if len(selected) >= top_n:
                break
            
            profile = self.rag_profiles[rag_id]
            complexity = profile.get("complexity", "medium")
            category = category_map.get(rag_id, "other")
            
            # Prefer diversity in complexity and category
            if len(selected) < 2:
                # Always include top 2
                selected.append((rag_id, score, explanation))
                used_complexities.add(complexity)
                used_categories.add(category)
            elif complexity not in used_complexities or category not in used_categories:
                # Prefer different complexity/category
                selected.append((rag_id, score, explanation))
                used_complexities.add(complexity)
                used_categories.add(category)
            elif score > 0.3:  # Still include if score is decent
                selected.append((rag_id, score, explanation))
                used_complexities.add(complexity)
                used_categories.add(category)
        
        # If we don't have enough, fill with remaining top scores
        if len(selected) < top_n:
            for rag_id, score, explanation in all_recommendations:
                if len(selected) >= top_n:
                    break
                if not any(s[0] == rag_id for s in selected):
                    selected.append((rag_id, score, explanation))
        
        return selected[:top_n]
    
    def _score_rag_system(
        self, 
        profile: Dict[str, Any], 
        requirements: UserRequirements
    ) -> Tuple[float, Dict[str, Any]]:
        """Score a RAG system against requirements with multi-select support"""
        score = 0.0
        max_score = 0.0
        explanation = {
            "why_recommended": [],
            "why_not_recommended": [],
            "factors": {}
        }
        
        # Use case matching (high weight) - handle multi-select
        max_score += 35
        use_cases = requirements.use_case if isinstance(requirements.use_case, list) else [requirements.use_case]
        profile_use_cases = profile.get("use_cases", [])
        
        matching_use_cases = [uc for uc in use_cases if uc in profile_use_cases]
        if matching_use_cases:
            match_ratio = len(matching_use_cases) / len(use_cases)
            score += 35 * match_ratio
            explanation["why_recommended"].append(
                f"Excellent for: {', '.join(matching_use_cases)}"
            )
        else:
            explanation["why_not_recommended"].append(
                f"Not specifically designed for selected use cases"
            )
        
        # Data type matching - handle multi-select
        max_score += 15
        data_types = requirements.data_type if isinstance(requirements.data_type, list) else [requirements.data_type]
        
        if "multi_modal" in data_types and profile.get("id") == "multimodal_rag":
            score += 15
            explanation["why_recommended"].append("Perfect for multi-modal data")
        elif "graph" in data_types and profile.get("id") == "graph_rag":
            score += 15
            explanation["why_recommended"].append("Perfect for graph/structured data")
        elif "structured" in data_types and profile.get("id") in ["graph_rag", "knowledge_enhanced_rag"]:
            score += 12
        elif "text" in data_types and profile.get("id") != "multimodal_rag":
            score += 10
        elif "multi_modal" not in data_types and profile.get("id") == "multimodal_rag":
            score += 2
        
        # Latency matching - handle multi-select
        max_score += 20
        latencies = requirements.latency_requirement if isinstance(requirements.latency_requirement, list) else [requirements.latency_requirement]
        profile_latency = profile.get("latency", "near_real_time")
        
        best_latency_score = max([self._match_latency(lat, profile_latency) for lat in latencies])
        score += best_latency_score * 20
        if best_latency_score >= 0.8:
            explanation["why_recommended"].append(f"Latency matches: {profile_latency}")
        
        # Accuracy priority matching - handle multi-select
        max_score += 15
        accuracies = requirements.accuracy_priority if isinstance(requirements.accuracy_priority, list) else [requirements.accuracy_priority]
        profile_accuracy = profile.get("accuracy", "medium")
        
        best_accuracy_score = max([self._match_accuracy(acc, profile_accuracy) for acc in accuracies])
        score += best_accuracy_score * 15
        if best_accuracy_score >= 0.8:
            explanation["why_recommended"].append(f"Accuracy level: {profile_accuracy}")
        
        # Industry matching (new field) - HIGHER WEIGHT for domain-specific
        if requirements.industry:
            max_score += 25  # Increased weight for industry matching
            industries = requirements.industry if isinstance(requirements.industry, list) else [requirements.industry]
            industry_map = {
                "healthcare": ["domain_specific_rag", "federated_rag", "knowledge_enhanced_rag"],
                "legal": ["domain_specific_rag", "knowledge_enhanced_rag", "corrective_rag"],
                "finance": ["domain_specific_rag", "knowledge_enhanced_rag", "streaming_rag"],
                "education": ["knowledge_enhanced_rag", "domain_specific_rag", "self_rag", "contextual_retrieval_rag"],
                "research": ["graph_rag", "knowledge_enhanced_rag", "domain_specific_rag", "recursive_multistep_rag"],
                "ecommerce": ["multimodal_rag", "hybrid_rag", "advanced_rag"],
                "customer_support": ["contextual_retrieval_rag", "memory_augmented_rag", "adaptive_rag"]
            }
            
            # Special handling: if multiple specialized industries, strongly favor domain-specific
            specialized_industries = ["healthcare", "legal", "finance", "education", "research"]
            has_specialized = any(ind in specialized_industries for ind in industries)
            specialized_list = [ind for ind in industries if ind in specialized_industries]
            
            if has_specialized and profile.get("id") == "domain_specific_rag":
                score += 25  # Strong boost for domain-specific when specialized industries mentioned
                explanation["why_recommended"].append(
                    f"Perfect for specialized domains: {', '.join(specialized_list)}"
                )
            elif has_specialized and profile.get("id") == "knowledge_enhanced_rag":
                score += 20  # Also boost knowledge-enhanced
                explanation["why_recommended"].append(
                    f"Excellent for specialized knowledge domains: {', '.join(specialized_list)}"
                )
            else:
                for industry in industries:
                    if industry in industry_map and profile.get("id") in industry_map[industry]:
                        score += 25 / len(industries)
                        explanation["why_recommended"].append(f"Recommended for {industry} industry")
        
        # Special features matching (new field)
        if requirements.special_features:
            max_score += 12
            features = requirements.special_features
            feature_map = {
                "privacy_preserving": ["federated_rag"],
                "real_time_updates": ["streaming_rag"],
                "long_term_memory": ["memory_augmented_rag"],
                "multi_step_reasoning": ["agentic_rag", "recursive_multistep_rag"],
                "error_correction": ["corrective_rag", "self_rag"],
                "tool_integration": ["agentic_rag"],
                "custom_components": ["modular_rag"],
                "multi_modal": ["multimodal_rag"],
                "graph_relationships": ["graph_rag"]
            }
            
            for feature in features:
                if feature in feature_map and profile.get("id") in feature_map[feature]:
                    score += 12 / len(features)
                    explanation["why_recommended"].append(f"Supports: {feature.replace('_', ' ')}")
        
        # Data sources matching (new field)
        if requirements.data_sources:
            max_score += 8
            sources = requirements.data_sources
            if "knowledge_graphs" in sources and profile.get("id") == "graph_rag":
                score += 8
            if "streaming" in sources and profile.get("id") == "streaming_rag":
                score += 8
            if "multimodal" in sources and profile.get("id") == "multimodal_rag":
                score += 8
        
        # Complexity tolerance - handle multi-select
        max_score += 10
        complexities = requirements.complexity_tolerance if isinstance(requirements.complexity_tolerance, list) else [requirements.complexity_tolerance or "medium"]
        profile_complexity = profile.get("complexity", "medium")
        
        best_complexity_score = max([self._match_complexity(comp, profile_complexity) for comp in complexities])
        score += best_complexity_score * 10
        
        # Team expertise consideration
        if requirements.team_expertise:
            max_score += 5
            expertise = requirements.team_expertise
            profile_complexity = profile.get("complexity", "medium")
            
            if expertise == "beginner" and profile_complexity in ["low", "medium"]:
                score += 5
            elif expertise == "intermediate" and profile_complexity in ["low", "medium", "high"]:
                score += 5
            elif expertise in ["advanced", "expert"]:
                score += 5  # Can handle any complexity
        
        # Data volume / scalability - handle multi-select
        max_score += 10
        data_volume = requirements.data_volume
        scalabilities = requirements.scalability_requirement if isinstance(requirements.scalability_requirement, list) else [requirements.scalability_requirement or "medium"]
        profile_scalability = profile.get("scalability", "medium")
        
        best_scalability_score = max([self._match_scalability(data_volume, scal, profile_scalability) for scal in scalabilities])
        score += best_scalability_score * 10
        
        # Budget constraints - handle multi-select
        max_score += 5
        budgets = requirements.budget if isinstance(requirements.budget, list) else [requirements.budget]
        profile_complexity = profile.get("complexity", "medium")
        
        for budget in budgets:
            if budget == "open_source" and profile_complexity in ["low", "medium"]:
                score += 5 / len(budgets)
            elif budget == "cloud_apis" and profile_complexity in ["medium", "high"]:
                score += 4 / len(budgets)
        
        # Normalize score to 0-1
        normalized_score = score / max_score if max_score > 0 else 0.0
        
        # Add bonus for exact matches
        if normalized_score > 0.7:
            normalized_score = min(1.0, normalized_score * 1.1)
        
        explanation["factors"] = {
            "use_case_match": len(matching_use_cases) > 0,
            "data_type_match": any(dt in ["text", "structured", "graph", "multi_modal"] for dt in data_types),
            "latency_match": best_latency_score,
            "accuracy_match": best_accuracy_score,
            "complexity_match": best_complexity_score,
            "scalability_match": best_scalability_score
        }
        
        return normalized_score, explanation
    
    def _match_latency(self, required: str, profile: str) -> float:
        """Match latency requirements (returns 0.0 to 1.0)"""
        latency_hierarchy = {
            "real_time": 1,
            "near_real_time": 2,
            "batch": 3,
            "flexible": 2
        }
        
        req_level = latency_hierarchy.get(required, 2)
        profile_level = latency_hierarchy.get(profile, 2)
        
        if required == "flexible":
            return 1.0
        
        if profile_level <= req_level:
            return 1.0
        elif profile_level == req_level + 1:
            return 0.6
        else:
            return 0.2
    
    def _match_accuracy(self, priority: str, profile: str) -> float:
        """Match accuracy priority (returns 0.0 to 1.0)"""
        accuracy_map = {
            "high": {"high": 1.0, "very_high": 1.0, "medium": 0.5, "low": 0.2},
            "medium": {"high": 0.8, "very_high": 0.9, "medium": 1.0, "low": 0.6},
            "low": {"high": 0.6, "very_high": 0.5, "medium": 0.8, "low": 1.0}
        }
        
        return accuracy_map.get(priority, {}).get(profile, 0.5)
    
    def _match_complexity(self, tolerance: str, profile: str) -> float:
        """Match complexity tolerance (returns 0.0 to 1.0)"""
        complexity_levels = {"low": 1, "medium": 2, "high": 3, "very_high": 4}
        
        tolerance_level = complexity_levels.get(tolerance, 2)
        profile_level = complexity_levels.get(profile, 2)
        
        if profile_level <= tolerance_level:
            return 1.0
        elif profile_level == tolerance_level + 1:
            return 0.5
        else:
            return 0.2
    
    def _match_scalability(self, volume: str, requirement: str, profile: str) -> float:
        """Match scalability requirements (returns 0.0 to 1.0)"""
        volume_levels = {"small": 1, "medium": 2, "large": 3, "enterprise": 4}
        scalability_levels = {"low": 1, "medium": 2, "high": 3}
        
        volume_level = volume_levels.get(volume, 2)
        req_level = scalability_levels.get(requirement, 2)
        profile_level = scalability_levels.get(profile, 2)
        
        if profile_level >= req_level:
            return 1.0
        elif profile_level == req_level - 1:
            return 0.6
        else:
            return 0.3
