import os
from pydantic import BaseModel
from openai import OpenAI

class EmailClassification(BaseModel):
    category: str
    confidence: float

sample_emails = [
    "我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！",
    "你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？",
    "等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！",
]

print("=== 開始執行 AI 客服信件自動分類系統 ===")

api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

for idx, email in enumerate(sample_emails, start=1):
    print(f"\n【測試信件 #{idx}】")
    print(f"原始內容：{email}")
    try:
        response = client.beta.chat.completions.parse(
            model="gemini-2.5-flash",
            messages=[
                {
                    "role": "system",
                    "content": "你是一個專業的客服信件分類員。請將信件分類為：'退貨'、'報修'、或'抱怨'，並給出 0 到 1 之間的信心水準。",
                },
                {"role": "user", "content": email},
            ],
            response_format=EmailClassification,
        )
        result = response.choices[0].message.parsed
        print(f"分類判定：{result.category}")
        print(f"AI 信心水準：{result.confidence}")
    except Exception as e:
        print(f"執行發生錯誤：{e}")
