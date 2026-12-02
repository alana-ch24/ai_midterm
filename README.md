# AI 客服信件自動分類系統（AI 小專案上線）

本專案使用 Python（`uv`）呼叫 LLM 進行客服信件自動分類，採用 **Pydantic 結構化輸出**將來信歸類為 `returns`（退換貨）、`repairs`（維修）與 `complaints`（客訴抱怨），並透過 **GitHub Actions** 自動執行與部署至 **GitHub Pages** 作品頁。

- 作品頁網址（GitHub Pages）：https://alana-ch24.github.io/ai_midterm/
- 儲存庫網址（GitHub Repo）：https://github.com/alana-ch24/ai_midterm

---

## 一、做了什麼（專案功能）

- **客服信件三分類**：自動判斷客服信件屬於 `returns`（退換貨）、`repairs`（維修）或 `complaints`（客訴抱怨）。
- **結構化輸出驗證**：使用 Pydantic `EmailClassification` 定義 `category`（限定三選一）、`confidence`（`0.0` ~ `1.0` 信心水準）與 `reason`（分類原因），確保輸出欄位格式固定且可解析。
- **成果匯出與網頁呈現**：執行後輸出 `results.json`，並由 `index.html` 透過 GitHub Pages 展示專案說明、執行結果與 AI 使用說明。

---

## 二、怎麼執行

### 1. 金鑰設定（安全規範）
- 本機開發時請將 API 金鑰放在本機 `.env`（已列入 `.gitignore`，**不會**推上 GitHub）。
- GitHub Actions 執行時，金鑰存放在 **Repository Secrets**（不寫死於程式碼，也不得提交至 repo 或 commit 歷史）。

### 2. 本機執行步驟（使用 `uv`）
```bash
uv pip install --system google-genai pydantic python-dotenv
python main.py
```

### 3. GitHub Actions 自動執行與部署
- 推送或觸發 `.github/workflows/deploy.yml` 後，workflow 會自動安裝套件、執行 `python main.py` 產生分類結果，並將作品頁部署至 GitHub Pages。

---

## 三、執行結果

| 編號 | 測試信件內容 | 分類判定 | 信心水準 | 分類原因 |
| :--- | :--- | :--- | :--- | :--- |
| #1 | 我昨天買的吹風機今天就壞了，根本吹不出熱風，請立刻幫我換一台新的！ | `returns` | `0.95` | 顧客收到商品隔天即損壞，且明確要求更換新機，符合退換貨處理範疇。 |
| #2 | 你們家這個藍牙耳機連藍牙一直斷線，說明書也看過了還是一樣，請問要怎麼送修？ | `repairs` | `0.95` | 客戶詢問藍牙耳機連線問題，並直接詢問要怎麼送修，符合維修分類。 |
| #3 | 等了五天包裹才送到，而且外箱還被壓爛了，雖然裡面東西沒壞但心情真的很差！ | `complaints` | `0.95` | 客戶主要針對物流配送速度慢以及外箱破損表達不滿，雖然商品未損壞，但整體消費體驗不佳，屬於客訴抱怨類別。 |

---

## 四、AI 使用說明

- **用了什麼工具**：使用 Google GenAI SDK（`google-genai`）呼叫 `gemini-3.5-flash-lite` 模型，搭配 Pydantic 進行結構化輸出，並以 GitHub / GitHub Actions / GitHub Pages 完成雲端執行與網頁發布。
- **用在哪裡**：用於 `main.py` 中對每封客服測試信件進行意圖分類、評估信心水準（`0.0` ~ `1.0`）並產生分類理由；同時在開發過程中借助 AI 協助排查 workflow 套件安裝、環境變數注入與模型版本問題。
- **自己修改或驗證了什麼**：
  1. 排查並修正 GitHub Actions 缺少 `google-genai` 套件與環境變數未傳入導致的執行失敗。
  2. 將原本已對新用戶停用的模型名稱更新為 `gemini-3.5-flash-lite`，並設定 `temperature=0.1` 與 Pydantic `response_schema` 驗證輸出結構。
  3. 實際執行 `python main.py` 驗證三筆測試信件皆能穩定輸出 `returns`、`repairs`、`complaints` 與合理理由，並同步更新 `README.md` 與 `index.html` 作品頁內容。
