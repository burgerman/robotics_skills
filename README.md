# Robotics Agent Service

This project leverages the **Gemini Robotics ER** model and Google ADK to build an intelligent robotics agent capable of identifying objects in images. It provides a visual representation of identified objects via an interactive HTML output.

## Features

- **Object Identification**: Uses `gemini-robotics-er-1.5-preview` to detect and label objects.
- **Visual Feedback**: Generates an interactive HTML page with points overlaid on the original image.
- **FastAPI Integration**: A ready-to-use API endpoint for processing image uploads and prompts.
- **Automated Image Processing**: Handles image resizing and normalization for optimal model performance.

## Demo

| Input Image | Output Visualization |
| :---: | :---: |
| ![Input Bread](sources/test_bread.jpg) | ![Output Bread](sources/test_bread_output.jpg) |
| *Prompt: "Identify all moldy bread and label them in the image."* | *Result: Interactive points with labels.*

## Project Structure

```text
├── agents/
│   └── robot_agent/
│       └── google_robot.py      # Gemini model integration logic
├── app/
│   ├── main.py                  # FastAPI application entry point
│   └── robot_helper.py          # Core service logic
├── shared/
│   └── client_setup.py          # Google GenAI client configuration
├── skills/
│   ├── image_resize_skill.py    # Image processing utilities
│   ├── parser_skill.py          # JSON parsing from model output
│   └── visualize_helper_skill.py # HTML/JavaScript visualization generator
├── sources/
│   └── test_bread.jpg           # Sample image for testing
└── test/
    ├── agent_test.py            # Local script test (opens browser)
    └── api_test.py              # API integration tests using pytest
```

## Getting Started

### Prerequisites

- Python 3.12 or higher
- A Google Cloud Project with the Gemini API enabled.
- A valid `GOOGLE_API_KEY`.

### Installation

1. **Clone the repository** (if applicable).
2. **Install dependencies and sync environment**:
   ```bash
   uv sync
   ```
3. **Configure Environment**:
   Create a `.env` file in the root directory and add your API key:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

### Running the API

Start the FastAPI server using `uv`:
```bash
uv run python app/main.py
```
The API will be available at `http://localhost:8000`. You can visit this URL in your browser to use the built-in test form.

### Running Tests

#### Local Logic Test
To test the core `robot_helper` logic and see the HTML output in your default browser:
```bash
uv run python test/agent_test.py
```

#### API Integration Test
To run the automated API tests:
```bash
uv run pytest test/api_test.py
```

## API Documentation

### POST `/robot-helper`
Processes an image and returns an interactive HTML visualization.

**Parameters (Form-Data):**
- `prompt` (string): Instruction for the agent (e.g., "Identify all moldy bread").
- `image` (file): The image file to analyze.

**Response:**
- `text/html`: An interactive visualization page.
