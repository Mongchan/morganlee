# 股票/ETF 爬蟲程式 - Yahoo Finance to Google Sheets

這是一個Python爬蟲程式，可以從Yahoo Finance抓取股票/ETF的歷史數據，並自動保存到Google Sheets。

## 功能特點

- 從Yahoo Finance抓取股票/ETF歷史數據
- 支持多種時間週期（1個月、3個月、6個月、1年、2年、5年、最大可用數據）
- 支持自定義日期範圍
- 支持日線、週線、月線數據
- 自動創建並保存數據到Google Sheets
- 友好的中文互動界面

## 系統要求

- Python 3.7 或更高版本
- Google Cloud Platform 帳號
- 網絡連接

## 安裝步驟

### 1. 安裝依賴套件

```bash
pip install -r requirements.txt
```

### 2. 設置 Google Sheets API

#### 步驟 2.1: 創建 Google Cloud Project

1. 訪問 [Google Cloud Console](https://console.cloud.google.com/)
2. 創建一個新項目或選擇現有項目
3. 在項目中啟用 Google Sheets API 和 Google Drive API

#### 步驟 2.2: 創建 Service Account

1. 在 Google Cloud Console 中，導航到 "IAM & Admin" > "Service Accounts"
2. 點擊 "Create Service Account"
3. 輸入服務帳號名稱（例如：stock-scraper）
4. 點擊 "Create and Continue"
5. 授予角色（可選擇 "Editor" 或根據需要自定義）
6. 點擊 "Done"

#### 步驟 2.3: 創建並下載憑證

1. 在 Service Accounts 列表中，點擊剛創建的服務帳號
2. 轉到 "Keys" 標籤
3. 點擊 "Add Key" > "Create new key"
4. 選擇 "JSON" 格式
5. 點擊 "Create"，JSON 檔案會自動下載
6. **重要**：將下載的 JSON 文件重命名為 `credentials.json` 並放在項目根目錄

#### 步驟 2.4: 啟用 API

1. 在 Google Cloud Console 中，導航到 "APIs & Services" > "Library"
2. 搜索並啟用以下 API：
   - Google Sheets API
   - Google Drive API

## 使用方法

### 基本使用

```bash
python stock_scraper.py
```

### 使用自定義憑證文件路徑

```bash
python stock_scraper.py /path/to/your/credentials.json
```

## 使用示例

運行程序後，按照提示輸入：

```
==================================================
Yahoo Finance 股票/ETF 數據抓取工具
==================================================

請輸入股票/ETF代號 (例如: AAPL, TSLA, SPY): AAPL

時間長度選項:
1. 1個月 (1mo)
2. 3個月 (3mo)
3. 6個月 (6mo)
4. 1年 (1y)
5. 2年 (2y)
6. 5年 (5y)
7. 最大可用數據 (max)
8. 自定義日期範圍

請選擇時間長度 (1-8): 4

數據間隔選項:
1. 日線 (1d)
2. 週線 (1wk)
3. 月線 (1mo)

請選擇數據間隔 (1-3): 1
```

程序會自動：
1. 從Yahoo Finance抓取指定的股票數據
2. 創建一個新的Google Sheet
3. 將數據保存到Google Sheet
4. 輸出Google Sheet的URL

## 常見股票/ETF代號

### 美國股票
- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet Inc. (Google)
- **MSFT** - Microsoft Corporation
- **TSLA** - Tesla Inc.
- **AMZN** - Amazon.com Inc.
- **META** - Meta Platforms Inc. (Facebook)
- **NVDA** - NVIDIA Corporation

### ETF
- **SPY** - SPDR S&P 500 ETF Trust
- **QQQ** - Invesco QQQ Trust (追踪納斯達克100)
- **VOO** - Vanguard S&P 500 ETF
- **VTI** - Vanguard Total Stock Market ETF
- **IWM** - iShares Russell 2000 ETF

### 台灣股票 (需要加 .TW 後綴)
- **2330.TW** - 台積電
- **2317.TW** - 鴻海
- **2454.TW** - 聯發科

## 數據欄位說明

生成的Google Sheet包含以下欄位：

- **Date**: 日期
- **Open**: 開盤價
- **High**: 最高價
- **Low**: 最低價
- **Close**: 收盤價
- **Volume**: 成交量
- **Dividends**: 股息
- **Stock Splits**: 股票拆分

## 注意事項

1. **憑證文件安全**: `credentials.json` 包含敏感信息，請勿上傳到公共代碼庫
2. **Google Sheets 權限**: 創建的 Google Sheet 默認只有 Service Account 可以訪問，您需要手動共享給自己的郵箱
3. **API 配額**: Google Sheets API 有使用配額限制，請避免頻繁請求
4. **數據準確性**: 數據來自 Yahoo Finance，僅供參考，不構成投資建議

## 故障排除

### 錯誤: 找不到認證文件

確保 `credentials.json` 文件在項目根目錄，或者通過命令行參數指定正確的路徑。

### 錯誤: Google Sheets 認證失敗

1. 檢查是否正確啟用了 Google Sheets API 和 Google Drive API
2. 確認 Service Account 有正確的權限
3. 檢查 JSON 憑證文件是否有效

### 錯誤: 無法獲取股票數據

1. 確認股票代號正確（注意大小寫）
2. 檢查網絡連接
3. 某些市場的股票可能需要特定後綴（如台灣股票需要 .TW）

## 項目結構

```
.
├── stock_scraper.py      # 主程序
├── requirements.txt      # Python 依賴
├── credentials.json      # Google Service Account 憑證 (需要自行創建)
├── README.md            # 說明文檔
└── index.html           # 項目首頁
```

## 授權

此項目為開源項目，供學習和個人使用。

## 免責聲明

本工具僅供學習和研究使用，所獲取的數據僅供參考，不構成任何投資建議。使用者應當自行承擔使用本工具所產生的風險。

## 貢獻

歡迎提交問題報告和功能建議！

## 聯繫方式

如有問題，請通過 GitHub Issues 聯繫。
