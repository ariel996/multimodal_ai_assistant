import os

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from multimodal_service import MultimodalService
from schemas import TextRequest, ImageRequest, MultimodalRequest


app = FastAPI(
    title="Multimodal AI Assistant",
    description="A FastAPI application that provides text and image analysis using OpenAI's GPT-4 model.",
    version="1.0.0"
)


assistant = MultimodalService()


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "message": "The Multimodal AI Assistant is running smoothly."
    }
    

@app.post("/analyze/text")
async def analyze_text(request: TextRequest):
    try:
        result = assistant.analyze_text_only(request.prompt)
        return {
            "success": True,
            "result": result,
            "prompt": request.prompt
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing text: {str(e)}")


@app.post("/analyze/image")
async def analyze_image(request: ImageRequest):
    try:
        result = assistant.analyze_image_from_url(request.image_url, request.prompt)
        return {
            "success": True,
            "result": result,
            "image_url": request.image_url,
            "prompt": request.prompt
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing image: {str(e)}")


@app.post("/analyze/multimodal")
async def analyze_multimodal(request: MultimodalRequest):
    try:
        result = assistant.analyze_multimodal(request.prompt, request.image_url)
        return {
            "success": True,
            "result": result,
            "image_url": request.image_url,
            "prompt": request.prompt
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing multimodal input: {str(e)}")


@app.post("/analyze/image-upload")
async def analyze_image_upload(prompt: str, file: UploadFile = File(...)):
    try:
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "rb") as f:
            content = await f.read()
            f.write(content)
        
        result = assistant.analyze_image_only(temp_path, prompt)
        
        os.remove(temp_path)
        
        return {
            "success": True,
            "result": result,
            "filename": file.filename,
            "prompt": prompt
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail
        }
    )