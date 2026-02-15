from google import genai
from dotenv import dotenv_values
from PIL import Image

config = dotenv_values(".env")

client = genai.Client(api_key=config["GEMINI_API_KEY"]) 
memory = [] # 리스트 이전 내역 저장

#role : 역할
#system: 코딩 전문가
#user: 사용자

while True:
    user_input = input("나: ")
    if user_input.lower() in ["exit", "quit","종료"]: break

    memory.append({"role": "user", "parts": [{"text": user_input}]}) # 사용자 입력 저장
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=memory
    )
    print(f"제미나이: {response.text}")
    memory.append({"role": "model", "parts": [{"text": response.text}]}) # 모델 응답 저장
