from google import genai
from dotenv import dotenv_values

config = dotenv_values(".env")
# print(config["GEMINI_API_KEY"])

client = genai.Client(api_key=config["GEMINI_API_KEY"])  # 객체 생성

# for model in client.models.list():
#     print(model.name)

response = client.models.generate_content(
    model="gemini-3-flash-preview",  # 어떤 모델을 쓰기 정함
    contents="전북대학교에 대해서 한 줄로 설명해줘",  # 우리가 제미나이에게 메시지를 보낼 내용,
    config={
        "temperature": 1.5,  # 모델이 답변을 생성할 때의 창의성 정도를 조절하는 매개변수입니다. 0~2 사이의 값을 가질 수 있으며, 값이 높을수록 모델이 더 창의적이고 다양하게 답변을 생성할 가능성이 높아집니다. 일반적으로 0.7에서 1.0 사이의 값을 사용하는 것이 일반적입니다.
        "max_output_tokens": 1024,
        "system_instruction": "당신은 친절한 대학 안내자입니다. 질문에 간결하고 명확하게 답변해주세요."
    }
)

print(response.text)