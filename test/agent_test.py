import os
import sys
import webbrowser
import tempfile

# Ensure the root directory is in the python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.robot_helper import robot_helper

def run_test():
    # Get the absolute path to the project root
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    img_path = os.path.join(project_root, "sources", "test_bread.jpg")
    prompt = "Identify all moldy bread and label them in the image."
    
    print(f"Running robot_helper with image: {img_path}")
    
    # Call the service
    html_output = robot_helper(img_path, prompt)
    
    # In a pure Python environment, we save the HTML to a temp file and open it in a browser
    # Check if the output looks like HTML (allowing for doctype, whitespace, etc.)
    if "<html" in html_output.lower():
        with tempfile.NamedTemporaryFile('w', delete=False, suffix='.html') as f:
            f.write(html_output)
            file_path = os.path.abspath(f.name)
        
        print(f"Success: HTML output generated. Opening {file_path} in your browser...")
        webbrowser.open('file://' + file_path)
    else:
        print("Error: Unexpected output format or processing failed.")
        print(f"Output received: {html_output[:200]}...")

if __name__ == "__main__":
    run_test()
