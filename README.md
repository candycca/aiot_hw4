# 🎨 TextToImage Streamlit Generator

這是一個基於 Streamlit 與 Diffusers 的 AI 圖像生成網頁應用程式。它整合了多種 Stable Diffusion 模型，讓使用者可以透過簡單的文字描述（支援中文）生成高品質的圖片。

## ✨ 功能特色

-   **多風格支援**：內建多種風格預設，並自動切換至最適合的模型：
    -   **Cinematic/Realistic**: 使用 `digiplay/majicMIX_realistic_v6` (寫實風格)
    -   **Anime/2D**: 使用 `stablediffusionapi/anything-v5` (動漫風格)
    -   **Oil Painting**: 使用 `dreamlike-art/dreamlike-diffusion-1.0` (油畫藝術風格)
    -   **Cyberpunk**: 科幻霓虹風格
-   **智慧翻譯**：支援中文 Prompt 輸入，系統會自動偵測並翻譯成英文，讓生成效果更精準。
-   **一鍵隨機靈感**：提供隨機範例按鈕，快速填入高品質提示詞。
-   **圖片下載**：生成完成後，可直接下載 PNG 格式圖片。
-   **參數調整**：可自訂圖片尺寸 (Height/Width)、生成步數 (Steps)、生成張數與隨機種子 (Seed)。

## 🛠️ 安裝說明

### 1. 環境準備
建議使用 Conda 建立虛擬環境：

```bash
conda create -n mlhw4 python=3.10
conda activate mlhw4
```

### 2. 安裝套件
請確保已安裝必要的 Python 套件：

```bash
pip install -r requirements.txt
```

**主要依賴套件：**
-   `streamlit`
-   `diffusers==0.25.0`
-   `torch`
-   `transformers`
-   `accelerate`
-   `translate`
-   `safetensors`

## 🚀 使用方法

1.  **啟動應用程式**：
    在終端機執行以下指令：
    ```bash
    streamlit run app.py
    ```

2.  **操作步驟**：
    -   **左側選單**：選擇喜歡的風格 (Style)、圖片尺寸與生成參數。
    -   **輸入框**：輸入想要生成的畫面描述（例如：「一個在森林裡的精靈」），或點擊「🎲 隨機範例」。
    -   **生成**：點擊 `🚀 Generate Images` 按鈕。
    -   **下載**：滿意結果後，點擊圖片下方的下載按鈕保存圖片。

## ⚠️ 注意事項

-   本程式需要下載數個 Stable Diffusion 模型（每個約 2-4 GB），初次執行時請耐心等待下載完成。
-   建議使用具備 GPU (CUDA) 或 Mac (MPS) 加速的電腦執行，以獲得最佳生成速度。
-   若遇到翻譯失敗，系統會自動嘗試備用翻譯方案或使用原文。

## 📝 專案結構

```
.
├── app.py              # 主程式碼
├── requirements.txt    # 依賴套件清單
├── log.md              # 開發日誌
├── steps.md            # 開發步驟規劃
└── ref/                # 參考資料
```
