from agents.robot_agent.google_robot import call_gemini_robotics_er
from skills.image_resize_skill import get_image_resized
from skills.visualize_helper_skill import generate_point_html

async def robot_helper(img_file_path, prompt) -> str:
    """
    Main service entry point for identifying objects in an image.

    Args:
        img_file_path (str): The path to the image file to process.
        prompt (str): The user's prompt to identify objects in the image.

    Returns:
        str: An HTML string representing the visualization of the identified points on the image.
    """
    try:
        img = get_image_resized(img_file_path)
        json_output = call_gemini_robotics_er(img, prompt)
        html_str_to_display = generate_point_html(img, json_output)
        return html_str_to_display
    except Exception as e:
        # Return a simple error HTML if something fails.
        return f"<html><body><h3>Error processing image: {str(e)}</h3></body></html>"