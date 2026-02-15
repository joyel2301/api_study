from google import genai
from dotenv import dotenv_values
from PIL import Image

config = dotenv_values(".env")

client = genai.Client(api_key=config["GEMINI_API_KEY"]) 

# 멀티턴을 채팅 세션임 그래서 system role이 필요

chat =client.chats.create(
    model="gemini-2.5-flash",
    config={
        "system_instruction": "you are a helpful assistant that provides concise and clear answers to the user's questions."
    }
    
)
# 멀티턴 시작
while True:
    user_input = input("나: ")
    if user_input.lower() in ["exit", "quit","종료"]: break

    chat.send_message(user_input) # 사용자 입력 저장
    response = chat.send_message(user_input) # 모델 응답 저장
    print(f"제미나이: {response.text}")