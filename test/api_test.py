import os
import sys
import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient

# Ensure the root dir in python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app

client = TestClient(app)

# a mock for robot_helper to test the logic without real calls of VLM API
@patch("app.main.robot_helper")
def test_api_robot_helper_success(mock_helper):
    """
    Test robot-helper endpoint with a sample image and prompt (MOCKED).
    """
    # mock config: to return a sample HTML response
    mock_helper.return_value = "<html><title>Point Visualization</title><body>Success</body></html>"
    
    # absolute path of img file for test
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    img_path = os.path.join(project_root, "sources", "test_bread.jpg")
    
    # Check if img exists
    assert os.path.exists(img_path), f"Image not found at {img_path}"
    
    prompt = "Identify all moldy bread and label them in the image."
    
    # Open the image file in binary mode
    with open(img_path, "rb") as image_file:
        files = {"image": ("test_bread.jpg", image_file, "image/jpeg")}
        data = {"prompt": prompt}
        
        # A POST Request
        response = client.post("/robot-helper", data=data, files=files)

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "<html" in response.text.lower()
    assert "Point Visualization" in response.text

def test_api_root():
    """Test the root endpoint for testing form."""
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Robotics Agent Test" in response.text

def test_api_robot_helper_missing_input():
    """Test the endpoint with missing prompt."""
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sources", "test_bread.jpg"), "rb") as f:
        response = client.post("/robot-helper", files={"image": f})
    assert response.status_code == 422

if __name__ == "__main__":
    pytest.main([__file__])
