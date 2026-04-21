# TSMC ESG Dashboard — Streamlit

**SAM 503 ESG Analytics | Illinois Tech · Stuart Business School · Spring 2025**

互動式 TSMC ESG 儀表板，部署於 Streamlit Cloud。

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

---

## 🚀 快速開始

### 本地執行

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

### Streamlit Cloud 部署（免費）

1. Fork 或 Push 此專案到您的 GitHub
2. 前往 **https://share.streamlit.io**
3. 點擊 **New app**
4. 選擇您的 repository
5. Main file path：`streamlit_app.py`
6. 點擊 **Deploy!**

---

## 📊 儀表板頁面

| 頁面 | 內容 |
|------|------|
| 🏠 總覽 | KPI 摘要、GHG 堆疊圖、目標進度條 |
| 🌍 環境指標 | 溫室氣體、能源與再生能源、碳強度 |
| 👥 社會指標 | 員工人數、訓練時數、管理職女性比例 |
| 🏛️ 治理指標 | 揭露品質交通燈、董事會結構 |
| 📈 GHG 與營收 | 脫鉤分析、指數化比較、數據表 |
| ⚠️ 重大性分析 | TDDM 12 項重大議題、挑戰、建議 |

---

## 📋 資料來源

- TSMC 2024 永續報告書（保證：DNV Business Assurance Co. Ltd.）
- TSMC 2023、2022 永續報告書
- TSMC 2024 年報（SEC Form 20-F）
- 框架：GHG Protocol / GRI / SASB / TCFD / SBTi

---

## 📦 檔案結構

```
tsmc-esg-streamlit/
├── streamlit_app.py   # 主程式（Streamlit 應用）
├── requirements.txt   # 套件清單
├── README.md          # 說明文件
└── .gitignore         # Git 忽略設定
```

---

## 🎓 課程資訊

| 項目 | 內容 |
|------|------|
| 課程 | SAM 503 ESG Analytics and Management |
| 學校 | Illinois Tech, Stuart School of Business |
| 學期 | Spring 2025 |
| 分析公司 | TSMC（台積電）|
| 報告年度 | 2024 |
