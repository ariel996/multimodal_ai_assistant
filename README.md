# Multimodal AI Assistant

## What is this project?

This is a simple AI assistant. It can read and understand two types of things:
- **Text**: You write a question, and the AI answers it.
- **Images**: You show an image, and the AI talks about it.

The AI uses a powerful model called GPT-4 from OpenAI.

## What can it do?

- **Analyze text**: Send a text question and get an answer
- **Analyze images**: Send an image and ask questions about it
- **Health check**: Check if the application is working

## How to use it

### 1. Install Python

You need Python on your computer. Download it from [python.org](https://www.python.org/)

### 2. Install the libraries

Open a terminal and go to the project folder:

```bash
cd path_to_project_folder/
```

Then install the required libraries:

```bash
pip install -r requirements.txt
```

### 3. Set up your API key

You need an API key from Azure OpenAI. Create a `.env` file in the project folder and add:

```
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=your_endpoint_here
DEPLOYMENT_NAME=your-deployment-name
API_VERSION=your-api-version
```

### 4. Run the application

Start the application with this command:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see a message like "Server started on http://127.0.0.1:8000"

### 5. Test the API

Open another terminal and test it:

**Test text analysis:**
```bash
curl -X POST "http://127.0.0.1:8000/analyze/text" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is Python?"}'
```

**Test image analysis:**
```bash
curl -X POST "http://127.0.0.1:8000/analyze/image" \
  -H "Content-Type: application/json" \
  -d '{"image_url": "https://example.com/image.jpg", "prompt": "What is in this image?"}'
```

**Check if the app is working:**
```bash
curl "http://127.0.0.1:8000/health"
```

## Project files

- `main.py` - The main application
- `multimodal_service.py` - The AI service that talks to OpenAI
- `schemas.py` - Data format definitions
- `config.py` - Settings
- `requirements.txt` - List of libraries needed
- `Dockerfile` - For running the app in a container
- `test_api.py` - Tests for the application

## Requirements

- Python 3.8 or higher
- Azure OpenAI API key
- Internet connection

## What you need to know

This application is built with FastAPI, a modern Python web framework. It is very fast and easy to use.
