# AI 客服信件自動分類系統（AI Midterm Project）

本專案實作一個客服信件自動分類系統，將顧客來信結構化分類為 **`returns`（退換貨）**、**`repairs`（維修）** 與 **`complaints`（客訴抱怨）** 三大類別，並結合 **GitHub Actions** 自動執行與 **GitHub Pages** 展示成果。

- 專案網址：https://alana-ch24.github.io/ai_midterm/
- 儲存庫網址：https://github.com/alana-ch24/ai_midterm

## 系統架構與技術堆疊

- **程式語言與套件管理**：Python、`uv`
- **結構化輸出驗證**：Pydantic（`BaseModel`、`Field`、`Literal`），強制規範輸出欄位型別、合法分類標籤與信心水準區間（`0.0` ~ `1.0`）
- **AI 模型與 SDK**：Google GenAI SDK（`google-genai`），使用 `gemini-3.5-flash-lite` 搭配 `response_mime_type="application/json"` 與 `response_schema`
- **自動化與部署**：GitHub Actions（`.github/workflows/deploy.yml`）與 GitHub Pages

## AI 設計與運作說明

1. **分類定義**：
   - `returns`：商品瑕疵、不符預期、要求退貨或更換新品。
   - `repairs`：商品功能異常、故障排除無效、詢問送修或保固維修流程。
   - `complaints`：針對配送延遲、包裝破損、服務態度或整體消費體驗表達不滿。
2. **結構化輸出與低溫設定**：
   - 透過 Pydantic  schema 約束模型回傳格式，降低自由文字解析失敗的風險。
   - 將 `temperature` 設為 `0.1`，讓分類結果維持穩定一致。
3. **安全性與限制**：
   - API 金鑰存放在 GitHub Secrets，不寫死於程式碼或提交 `.env` 至版本控制。
   - 目前以預設測試信件批次展示分類結果；若串接真實客服信箱，仍需人工複核低信心或高風險客訴案件。

## 實際執行輸出範例

| 編號 | 測試信件內容 | 分類判定 | 信心水準 | 分類原因 |
| :--- | :--- | :--- | :--- | :--- |
| #1 | 我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！ | `returns` | `0.95` | 顧客收到商品隔天即損壞，且明確要求更換新機，符合退換貨處理範疇。 |
| #2 | 你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？ | `repairs` | `0.95` | 客戶詢問藍牙耳機連線問題，並直接詢問要怎麼送修，符合維修分類。 |
| #3 | 等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！ | `complaints` | `0.95` | 客戶主要針對物流配送速度慢以及外箱破損表達不滿，整體消費體驗不佳，屬於客訴抱怨類別。 |
