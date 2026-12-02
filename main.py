import json
import os
from typing import Literal
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


class EmailClassification(BaseModel):
    category: Literal["returns", "repairs", "complaints"] = Field(
        description="客服信件分類：returns（退換貨）、repairs（維修）、complaints（客訴抱怨）"
    )
    confidence: float = Field(
        ge=0.0, le=1.0, description="AI 分類信心水準，介於 0.0 到 1.0 之間"
    )
    reason: str = Field(description="簡短說明分類原因")


TEST_EMAILS = [
    "我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！",
    "你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？",
    "等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！",
]


def main() -> None:
    print("=== 開始執行 AI 客服信件自動分類系統 ===")
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("找不到 API Key，請確認 GitHub Secrets 設定。")

    client = genai.Client(api_key=api_key)
    records = []

    for idx, email_text in enumerate(TEST_EMAILS, start=1):
        print(f"【測試信件 #{idx}】")
        print(f"原始內容：{email_text}")
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"請將以下客服信件分類為 returns、repairs 或 complaints：\n{email_text}",
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=EmailClassification,
                    temperature=0.1,
                ),
            )
            result: EmailClassification = response.parsed
            print(f"分類判定：{result.category}")
            print(f"AI 信心水準：{result.confidence}")
            print(f"分類原因：{result.reason}")
            records.append(
                {
                    "id": idx,
                    "email": email_text,
                    "category": result.category,
                    "confidence": result.confidence,
                    "reason": result.reason,
                }
            )
        except Exception as exc:
            print(f"執行發生錯誤：{exc}")
            records.append(
                {
                    "id": idx,
                    "email": email_text,
                    "category": "error",
                    "confidence": 0.0,
                    "reason": str(exc),
                }
            )

    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print("=== 已輸出 results.json ===")


if __name__ == "__main__":
    main()
