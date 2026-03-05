import os
import shutil
import tempfile
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse
from app.robot_helper import robot_helper

app = FastAPI(title="Robotics Agent API")

@app.post("/robot-helper", response_class=HTMLResponse)
async def api_robot_helper(
    prompt: str = Form(...),
    image: UploadFile = File(...)
):
    """
    API endpoint to identify objects in an image.
    
    Args:
        prompt (str): User instruction to identify objects.
        image (UploadFile): The image file to process.
        
    Returns:
        HTMLResponse: A visual representation of identified object points on the image.
    """
    # Create a tmp file to store the uploaded image
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(image.filename)[1]) as temp_image:
        try:
            # Copy uploaded content to temp file
            shutil.copyfileobj(image.file, temp_image)
            temp_path = temp_image.name
            
            # Close file handle so robot_helper (Pillow) can open it
            temp_image.close()
            
            # Call the robot_helper with the tmp path
            html_content = await robot_helper(temp_path, prompt)
            
            return HTMLResponse(content=html_content)
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")
        finally:
            # Clean up: ensure the temporary file is deleted
            if os.path.exists(temp_path):
                os.remove(temp_path)

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Simple root endpoint to provide a way to test the API with a form."""
    return """
    <html>
        <head><title>Robotics Agent Test</title></head>
        <body>
            <h2>Robotics Agent Object Identification</h2>
            <form action="/robot-helper" enctype="multipart/form-data" method="post">
                <label>Prompt: </label><br>
                <input name="prompt" type="text" value="Identify all objects in this image." style="width: 300px;"><br><br>
                <label>Image: </label><br>
                <input name="image" type="file" accept="image/*"><br><br>
                <input type="submit" value="Analyze Image">
            </form>
        </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
