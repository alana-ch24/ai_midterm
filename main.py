import os
from pydantic import BaseModel
from google import genai
from google.genai import types

class EmailClassification(BaseModel):
    category: str
    confidence: float

sample_emails = [
    "我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！",
    "你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？",
    "等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！",
]

print("=== 開始執行 AI 客服信件自動分類系統 ===")

api_key = os.environ.get("OPENAI_API_KEY")
client = genai.Client(api_key=api_key)

for idx, email in enumerate(sample_emails, start=1):
    print(f"\n【測試信件 #{idx}】")
    print(f"原始內容：{email}")
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=email,
            config=types.GenerateContentConfig(
                system_instruction="你是一個專業的客服信件分類員。請將信件分類為：'退貨'、'報修'、或'抱怨'，並給出 0 到 1 之間的信心水準。",
                response_mime_type="application/json",
                response_schema=EmailClassification,
            ),
        )
        result = EmailClassification.model_validate_json(response.text)
        print(f"分類判定：{result.category}")
        print(f"AI 信心水準：{result.confidence}")
    except Exception as e:
        print(f"執行發生錯誤：{e}")
