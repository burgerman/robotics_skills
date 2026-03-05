from google.genai import types
from shared.client_setup import google_client_setup
from skills.parser_skill import parse_json

MODEL_ID = "gemini-robotics-er-1.5-preview"

FORMAT_INSTRUCTION = """
Return the results in a JSON array of objects, each with 'point' and 'label' keys.
The answer should follow the JSON format:
    [{"point": <point>, "label": <label1>}, ...]
    The points are in [y, x] format normalized to 0-1000.
Example: [{"point": [640, 484], "label": "expired boxed milk"}]
"""

def call_gemini_robotics_er(img, prompt, config=None):
    client = google_client_setup()

    system_instruction = prompt + FORMAT_INSTRUCTION

    default_config = types.GenerateContentConfig(
        temperature=0.5,  # Lower temperature for more stable JSON output
        system_instruction=system_instruction,
        thinking_config=types.ThinkingConfig(thinking_budget=0)
    )

    if config is None:
        config = default_config
    else:
        # Merge if config is provided but lacks system instruction
        if not config.system_instruction:
            config.system_instruction = system_instruction
        if config.temperature is None:
            config.temperature = 0.5

    try:
        image_response = client.models.generate_content(
              model=MODEL_ID,
              contents=[img, prompt],
              config=config,
        )

        if not image_response.text:
            print("Warning: Model returned an empty response.")
            return "[]"

        print(image_response.text)
        return parse_json(image_response.text)
    except Exception as e:
        print(f"Error calling Gemini model: {e}")
        return "[]"