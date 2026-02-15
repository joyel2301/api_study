from google import genai
from dotenv import dotenv_values
from PIL import Image

config = dotenv_values(".env")


client = genai.Client(api_key=config["GEMINI_API_KEY"]) 
Img = Image.open("q.jpg")   


response = client.models.generate_content(
    model="gemini-3-flash-preview",  
    contents=["이 사진에 대해 설명해줘", Img]
)
print(response.text)