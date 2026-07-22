import base64
import requests
from openai import AzureOpenAI
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    DEPLOYMENT_NAME,
    API_VERSION,
)


class MultimodalService:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=AZURE_OPENAI_API_KEY,
            api_version=API_VERSION,
            azure_endpoint=AZURE_OPENAI_ENDPOINT,
        )
        self.deployment_name = DEPLOYMENT_NAME
    
    
    def encode_image_to_base64(self, image_path: str) -> str:
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
        return encoded_string
    
    
    def download_image_as_base64(self, image_url: str) -> str:
        response = requests.get(image_url)
        response.raise_for_status()
        return base64.b64encode(response.content).decode("utf-8")
    
    
    def analyze_text_only(self, prompt: str) -> str:
        message = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[{"role": "user", "content": prompt}],
            temperatur=0.7,
            max_tokens=1000
        )
        return message.choices[0].message.content
    
    
    def analyze_image_only(self, image_path: str, prompt: str) -> str:
        image_data = self.encode_image_to_base64(image_path)
        message = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[
                {"role": "user",
                 "content": [
                     {
                         "type": "text",
                         "text": prompt
                     },
                     {
                         "type": "image_url",
                         "image_url": {
                             "url": f"data:image/png;base64,{image_data}"
                         }
                     }
                 ]
                 }
            ],
            max_tokens=1000
        )
        return message.choices[0].message.content
    
    
    def analyze_image_from_url(self, image_url: str, prompt: str) -> str:
        message = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ],
            max_tokens=1000
        )
        return message.choices[0].message.content
    
    
    def analyze_multimodal(self, prompt: str, image_path: str = None, image_url: str = None) -> str:
        if image_path:
            return self.analyze_image_only(image_path, prompt)
        elif image_url:
            return self.analyze_image_from_url(image_url, prompt)
        else:
            return self.analyze_text_only(prompt)