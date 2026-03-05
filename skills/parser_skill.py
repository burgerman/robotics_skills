import json
import re

def parse_json(json_output):
    """Parses JSON from a string, stripping markdown fences if present."""
    if not json_output:
        return ""

    # Use regex to find the content inside ```json ... ``` or similar
    match = re.search(r"```(?:json|JSON)?\n?(.*?)\n?```", json_output, re.DOTALL)
    if match:
        return match.group(1).strip()

    # If no fences found, try to see if it's just raw JSON
    # We strip any whitespace
    stripped_output = json_output.strip()
    if (stripped_output.startswith("[") and stripped_output.endswith("]")) or \
       (stripped_output.startswith("{") and stripped_output.endswith("}")):
        return stripped_output

    return json_output