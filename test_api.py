import pytest
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


class TestHealthCheck:
    def test_health_check(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestTextAnalysis:
    def test_analysis_text_success(self):
        response = client.post("/analyze/text", json={"prompt": "Hello"})
        assert response.status_code == 200
        assert "result" in response.json()
    
    
    def test_analyze_image_success(self):
        response = client.post(
            "/analyze/image", 
            json={
                "prompt": "Describe for me this picture",
                "image_url": "https://www.pexels.com/photo/urban-contrast-modern-towers-and-old-buildings-in-shanghai-38667800/"
                }
            )
        assert response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])