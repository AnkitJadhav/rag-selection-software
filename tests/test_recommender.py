"""
Tests for recommender service
"""
import pytest
from app.services.recommender import RAGRecommender
from app.schemas.requirements import UserRequirements, ExistingInfrastructure


def test_recommender_initialization():
    """Test recommender initialization"""
    recommender = RAGRecommender()
    assert recommender is not None
    assert recommender.rag_profiles is not None


def test_basic_recommendation():
    """Test basic recommendation"""
    recommender = RAGRecommender()
    requirements = UserRequirements(
        data_type="text",
        data_volume="medium",
        use_case="question_answering",
        latency_requirement="near_real_time",
        accuracy_priority="high",
        budget="open_source"
    )
    
    recommendations = recommender.recommend(requirements)
    assert len(recommendations) > 0
    assert all(isinstance(r[0], str) for r in recommendations)  # rag_id
    assert all(0.0 <= r[1] <= 1.0 for r in recommendations)  # score
    assert all(isinstance(r[2], dict) for r in recommendations)  # explanation


def test_top_recommendations():
    """Test getting top recommendations"""
    recommender = RAGRecommender()
    requirements = UserRequirements(
        data_type="text",
        data_volume="small",
        use_case="question_answering",
        latency_requirement="real_time",
        accuracy_priority="medium",
        budget="open_source"
    )
    
    top = recommender.get_top_recommendations(requirements, top_n=3)
    assert len(top) == 3
    # Scores should be in descending order
    scores = [r[1] for r in top]
    assert scores == sorted(scores, reverse=True)


def test_latency_matching():
    """Test latency matching logic"""
    recommender = RAGRecommender()
    
    # Real-time requirement should prefer real-time systems
    score1 = recommender._match_latency("real_time", "real_time")
    score2 = recommender._match_latency("real_time", "batch")
    assert score1 > score2


def test_accuracy_matching():
    """Test accuracy matching logic"""
    recommender = RAGRecommender()
    
    # High priority should match high accuracy
    score1 = recommender._match_accuracy("high", "high")
    score2 = recommender._match_accuracy("high", "low")
    assert score1 > score2
