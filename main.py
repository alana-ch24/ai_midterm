import os
import json
from pydantic import BaseModel, Field
from openai import OpenAI

# 1. 結構化輸出模型：強制 AI 回傳分類、信心水準、摘要與建議處理方式
class EmailClassification(BaseModel):
    category: str = Field(description="分類結果，只能是：退貨、報修、抱怨")
    confidence: float = Field(description="分類的信心水準，0.0 到 1.0 之間")
    summary: str = Field(description="用一句話總結客戶的核心問題")
    suggested_action: str = Field(description="建議客服人員採取的下一步行動")

# 2. 準備三封不同類型的測試客訴信
sample_emails = [
    "我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！",
    "你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？",
    "等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！"
]

client = OpenAI()

print("=== 開始執行 AI 客服信件自動分類系統 ===\n")

for idx, email in enumerate(sample_emails, start=1):
    print(f"【測試信件 #{idx}】")
    print(f"原始內容：{email}")
    try:
        response = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "你是一個專業的電商客服主管，負責將客戶來信精準分類並提供處理建議。"
                },
                {"role": "user", "content": email}
            ],
            response_format=EmailClassification,
        )
        result = response.choices[0].message.parsed
        print("AI 結構化輸出結果：")
        print(json.dumps(result.model_dump(), ensure_ascii=False, indent=2))
        print("-" * 50)
    except Exception as e:
        print(f"執行發生錯誤：{e}")
