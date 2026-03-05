import os
import sys
import pytest
from unittest.mock import AsyncMock, patch
from httpx import ASGITransport, AsyncClient

# Ensure the root dir in python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app

@pytest.mark.anyio
async def test_api_robot_helper_success():
    """
    Test robot-helper endpoint with a sample image and prompt (MOCKED).
    """
    # Use AsyncMock for the async robot_helper
    with patch("app.main.robot_helper", new_callable=AsyncMock) as mock_helper:
        # mock config: to return a sample HTML response
        mock_helper.return_value = "<html><title>Point Visualization</title><body>Success</body></html>"
        
        # absolute path of img file for test
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        img_path = os.path.join(project_root, "sources", "test_bread.jpg")
        
        # Check if img exists
        assert os.path.exists(img_path), f"Image not found at {img_path}"
        
        prompt = "Identify all moldy bread and label them in the image."
        
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            # Open the image file in binary mode
            with open(img_path, "rb") as image_file:
                files = {"image": ("test_bread.jpg", image_file, "image/jpeg")}
                data = {"prompt": prompt}
                
                # A POST Request
                response = await client.post("/robot-helper", data=data, files=files)
                
                assert response.status_code == 200
                assert "Success" in response.text
                mock_helper.assert_called_once()

@pytest.mark.anyio
async def test_api_root():
    """Test the root endpoint for testing form."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "Robotics Agent Test" in response.text

@pytest.mark.anyio
async def test_api_robot_helper_missing_input():
    """Test the endpoint with missing prompt."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    img_path = os.path.join(project_root, "sources", "test_bread.jpg")
    
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        with open(img_path, "rb") as f:
            response = await client.post("/robot-helper", files={"image": f})
        assert response.status_code == 422

if __name__ == "__main__":
    pytest.main([__file__])
