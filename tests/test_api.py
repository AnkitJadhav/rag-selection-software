"""
Tests for API endpoints
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_list_rag_systems():
    """Test listing all RAG systems"""
    response = client.get("/api/v1/rag-systems")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]


def test_get_rag_system_detail():
    """Test getting RAG system detail"""
    response = client.get("/api/v1/rag-systems/basic_rag")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "basic_rag"
    assert "name" in data
    assert "description" in data


def test_get_nonexistent_rag_system():
    """Test getting non-existent RAG system"""
    response = client.get("/api/v1/rag-systems/nonexistent")
    assert response.status_code == 404


def test_list_frameworks():
    """Test listing frameworks"""
    response = client.get("/api/v1/frameworks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "name" in data[0]


def test_recommend_endpoint():
    """Test recommendation endpoint"""
    request_data = {
        "data_type": "text",
        "data_volume": "medium",
        "use_case": "question_answering",
        "latency_requirement": "near_real_time",
        "accuracy_priority": "high",
        "budget": "open_source"
    }
    response = client.post("/api/v1/recommend", json=request_data)
    assert response.status_code == 200
    data = response.json()
    assert "top_recommendations" in data
    assert len(data["top_recommendations"]) > 0
    assert "comparison_matrix" in data


def test_compare_endpoint():
    """Test compare endpoint"""
    response = client.post("/api/v1/compare", json=["basic_rag", "advanced_rag"])
    assert response.status_code == 200
    data = response.json()
    assert "systems" in data
    assert "comparison_points" in data
