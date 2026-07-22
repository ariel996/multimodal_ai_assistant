from pydantic import BaseModel
from typing import Optional


class TextRequest(BaseModel):
    prompt: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "prompt": "Please explain the concept of artificial intelligence in simple terms."
            }
        }
        

class ImageRequest(BaseModel):
    prompt: str
    image_url: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "prompt": "Please describe the contents of the image.",
                "image_url": "https://example.com/image.jpg"
            }
        }


class MultimodalRequest(BaseModel):
    prompt: str
    image_url: Optional[str] = None