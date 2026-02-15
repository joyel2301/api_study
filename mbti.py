from dotenv import dotenv_values
from google import genai
from google.genai import types
import json

config = dotenv_values(".env")
client = genai.Client(api_key=config["GEMINI_API_KEY"])

def generate_mbti_questions():
    prompt = """
MBTI 성격 유형을 기반으로 객관식 질문 4개를 JSON 형식으로 만들어줘.
각 질문은 다음 MBTI 요소 순서대로 판별해야해.
1. 외향성(E)과 내향성(I)
2. 감각(S)과 직관(N)
3. 사고(T)와 감정(F)
4. 판단(J)과 인식(P)

그리고 반드시 아래 형식의 JSON으로만 출력해줘.

{
    "questions": [
        {
            "question": "질문 텍스트",
            "options": {
                "a": "첫 번째 보기",
                "b": "두 번째 보기"
            },
            "types": {
                "a": "E",
                "b": "I"
            }
        }
    ]
}
"""

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return response.text

def take_mbti_test(questions_json_text : str) -> str:
    data = json.loads(questions_json_text)

    mbti = "" #결과 누적을 저장할 문자

    for i, item in enumerate(data["questions"], start=1):
        print(f"[질문 {i}] {item['question']}")
        print(f"a. {item['options']['a']}")
        print(f"b. {item['options']['b']}")
        print()

        while True:
            answer = input("답변을 입력해주세요 (a/b): ").strip().lower()
            if answer in ['a', 'b']:
                break
            print("a 또는 b 중에서 입력해주세요.")
        mbti += item["types"][answer]
        print("_" * 30)
    return mbti

def mbti_analysis(mbti_type : str) -> str:
    prompt = f"당신은 MBTI 전문가입니다. 사용자의 MBTI 유형이 {mbti_type}인 경우, 그 사람의 성격 특성과 강점, 약점을 간결하게 설명해주세요."
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )
    return response.text

if __name__ == "__main__":
    print("==== 간단한 MBTI 테스트 ====")
    questions_json = generate_mbti_questions()
    print(questions_json)

    mbti_type = take_mbti_test(questions_json)
    print(f"\n\n\n 당신의 MBTI 유형은 {mbti_type}입니다.")

    result = mbti_analysis(mbti_type)
    print("\n==== MBTI 분석 결과 ====")
    print(result)