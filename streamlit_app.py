"""
streamlit_app.py
----------------
TSMC ESG Dashboard — Streamlit Cloud
SAM 503 ESG Analytics | Illinois Tech | Spring 2025

Deploy:
    streamlit run streamlit_app.py
    或上傳到 https://share.streamlit.io
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

# ── 頁面設定 ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TSMC ESG Dashboard 2024",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── 顏色設定 ──────────────────────────────────────────────────────────
TEAL    = "#0F6E56"
TEAL_DK = "#004D40"
TEAL_LT = "#E0F2F1"
GREEN   = "#3B6D11"
GREEN_LT= "#EAF3DE"
BLUE    = "#185FA5"
BLUE_MID= "#85B7EB"
AMBER   = "#BA7517"
AMBER_LT= "#FAEEDA"
RED     = "#A32D2D"
RED_LT  = "#FCEBEB"
PURPLE  = "#534AB7"
GRAY    = "#616161"

# ── TSMC 數據 2020-2024 ───────────────────────────────────────────────
YEARS      = [2020, 2021, 2022, 2023, 2024]
REVENUE    = [45.5, 56.8, 75.9, 69.3, 88.0]
SCOPE1     = [2.00, 2.15, 2.02, 1.60, 1.83]
SCOPE2     = [7.45, 8.15, 9.54, 10.19, 10.96]
SCOPE3     = [3.19, 4.30, 7.32, 7.38, 8.11]
ENERGY6    = [18890, 19830, 22000, 22400, 24700, 27456]
YEARS6     = [2019, 2020, 2021, 2022, 2023, 2024]
RENEW6     = [0.0, 3.0, 5.0, 10.4, 11.2, 14.1]
EMPLOYEES  = [56.8, 65.1, 73.7, 76.5, 84.5]
TRAIN_HRS  = [49.1, 63.1, 69.5, 85.4, 100.5]
WOMEN_MGMT = [13.0, 13.3, 13.3, 14.1, 14.6]

TOTAL_GHG  = [round(s1+s2+s3, 2) for s1, s2, s3 in zip(SCOPE1, SCOPE2, SCOPE3)]
INTENSITY  = [round(g*1e6/r) for g, r in zip(TOTAL_GHG, REVENUE)]
REV_IDX    = [round(r/REVENUE[0]*100) for r in REVENUE]
GHG_IDX    = [round(g/TOTAL_GHG[0]*100) for g in TOTAL_GHG]

# ── 自訂 CSS ──────────────────────────────────────────────────────────
st.markdown("""
<style>
.stApp { background-color: #FAFAFA; }
.masthead {
    background: #004D40;
    color: white;
    padding: 1.5rem 2rem 1.2rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
}
.masthead h1 { font-size: 1.6rem; font-weight: 700; margin: 0; }
.masthead p  { font-size: 0.85rem; opacity: 0.75; margin: 0.3rem 0 0; }
.yr-badge {
    background: white; color: #004D40;
    font-size: 0.8rem; font-weight: 700;
    padding: 4px 14px; border-radius: 99px;
    display: inline-block; margin-top: 0.8rem;
}
.kpi-card {
    background: #F5F5F4; border-radius: 10px;
    padding: 1rem 1.1rem; text-align: center;
}
.kpi-label { font-size: 0.72rem; color: #757575; margin-bottom: 4px; }
.kpi-value { font-size: 1.6rem; font-weight: 700; line-height: 1.1; }
.kpi-sub   { font-size: 0.7rem; color: #9E9E9E; margin-top: 4px; }
.story-box {
    border-left: 3px solid #0F6E56;
    background: #E0F2F1;
    padding: 0.7rem 1rem;
    border-radius: 0 8px 8px 0;
    margin-top: 0.6rem;
    font-size: 0.82rem;
    color: #424242;
    line-height: 1.55;
}
.story-box.challenge {
    border-color: #A32D2D; background: #FCEBEB; color: #424242;
}
.story-box.warn {
    border-color: #BA7517; background: #FAEEDA; color: #424242;
}
.story-box.recommend {
    border-color: #3B6D11; background: #EAF3DE; color: #424242;
}
.story-box h4 {
    font-size: 0.72rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.5px; margin-bottom: 0.3rem;
}
.story-box.challenge h4 { color: #A32D2D; }
.story-box.warn h4      { color: #BA7517; }
.story-box.recommend h4 { color: #3B6D11; }
.story-box h4 { color: #004D40; }
.tl-tile {
    border-radius: 8px; padding: 8px 10px;
    font-size: 0.8rem;
}
.tl-g { background: #EAF3DE; color: #3B6D11; }
.tl-a { background: #FAEEDA; color: #854F0B; }
.tl-r { background: #FCEBEB; color: #A32D2D; }
.mat-h { background: #FCEBEB; color: #A32D2D; border-radius: 8px; padding: 8px 10px; }
.mat-m { background: #FAEEDA; color: #854F0B; border-radius: 8px; padding: 8px 10px; }
.mat-l { background: #E0F2F1; color: #004D40; border-radius: 8px; padding: 8px 10px; }
.mat-title { font-size: 0.82rem; font-weight: 600; }
.mat-desc  { font-size: 0.72rem; margin-top: 3px; opacity: 0.85; line-height: 1.4; }
div[data-testid="stMetric"] { background: #F5F5F4; border-radius: 10px; padding: 0.8rem; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════
# 頁首
# ══════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="masthead">
  <h1>🌱 TSMC ESG Dashboard</h1>
  <p>Taiwan Semiconductor Manufacturing Company &nbsp;·&nbsp;
     SAM 503 ESG Analytics &nbsp;·&nbsp;
     Illinois Tech Stuart Business School</p>
  <span class="yr-badge">📅 報告年度：2024</span>
  &nbsp;&nbsp;
  <span style="font-size:0.75rem;opacity:0.8">
    保證機構：DNV Business Assurance Co. Ltd. &nbsp;|&nbsp;
    框架：GHG Protocol / GRI / SASB / TCFD
  </span>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════
# 側邊欄導覽
# ══════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 📊 導覽選單")
    page = st.radio(
        "選擇分析頁面",
        options=[
            "🏠 總覽",
            "🌍 環境指標",
            "👥 社會指標",
            "🏛️ 治理指標",
            "📈 GHG 與營收",
            "⚠️ 重大性分析",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown("""
**📋 資料來源**
- TSMC 2024 永續報告書
- TSMC 2023 永續報告書
- TSMC 2024 年報 (20-F)
- 保證：DNV Business Assurance

**🎓 課程**
SAM 503 ESG Analytics
Illinois Tech · Spring 2025
    """)

# ══════════════════════════════════════════════════════════════════════
# KPI 摘要列 (所有頁面共用)
# ══════════════════════════════════════════════════════════════════════
st.markdown("### 📌 2024 年度關鍵指標")
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown("""
    <div class="kpi-card">
      <div class="kpi-label">Scope 2 溫室氣體（市場基礎）</div>
      <div class="kpi-value" style="color:#A32D2D">10.96M</div>
      <div class="kpi-sub">tCO₂e &nbsp;▲ +8% vs 2023</div>
    </div>""", unsafe_allow_html=True)
with k2:
    st.markdown("""
    <div class="kpi-card">
      <div class="kpi-label">再生能源佔比</div>
      <div class="kpi-value" style="color:#BA7517">14.1%</div>
      <div class="kpi-sub">目標 60%（2030）— 僅達 24%</div>
    </div>""", unsafe_allow_html=True)
with k3:
    st.markdown("""
    <div class="kpi-card">
      <div class="kpi-label">管理職女性比例</div>
      <div class="kpi-value" style="color:#0F6E56">14.6%</div>
      <div class="kpi-sub">▲ +0.5 pp vs 2023 · 目標 18%</div>
    </div>""", unsafe_allow_html=True)
with k4:
    st.markdown("""
    <div class="kpi-card">
      <div class="kpi-label">碳強度（S1+S2+S3）</div>
      <div class="kpi-value" style="color:#3B6D11">237</div>
      <div class="kpi-sub">tCO₂e/$1M 營收 &nbsp;▼ −15% vs 2020</div>
    </div>""", unsafe_allow_html=True)

st.markdown("---")


# ══════════════════════════════════════════════════════════════════════
# 頁面路由
# ══════════════════════════════════════════════════════════════════════

# ──────────────────────────────────────────────────────────────────────
# 🏠 總覽
# ──────────────────────────────────────────────────────────────────────
if page == "🏠 總覽":
    st.markdown("## 🏠 總覽儀表板")

    col1, col2 = st.columns(2)

    # GHG stacked bar
    with col1:
        st.markdown("**溫室氣體排放（依範疇）2020–2024**")
        fig = go.Figure()
        fig.add_bar(x=YEARS, y=SCOPE1, name="Scope 1 直接排放",
                    marker_color=GREEN)
        fig.add_bar(x=YEARS, y=SCOPE2, name="Scope 2 市場基礎",
                    marker_color=BLUE)
        fig.add_bar(x=YEARS, y=SCOPE3, name="Scope 3 部分揭露",
                    marker_color=AMBER)
        fig.update_layout(barmode="stack", height=320,
                          margin=dict(l=0,r=0,t=10,b=0),
                          yaxis_title="百萬 tCO₂e",
                          legend=dict(orientation="h", y=-0.2))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("""<div class="story-box challenge">
<h4>挑戰</h4>
Scope 2 電力排放自 2020 年成長 +47%，因 3nm、2nm 製程擴廠。
絕對排放量上升 +65%，與 −30% 單位排放目標方向相反。
</div>""", unsafe_allow_html=True)

    # Energy dual axis
    with col2:
        st.markdown("**能源消耗與再生能源佔比 2019–2024**")
        fig2 = make_subplots(specs=[[{"secondary_y": True}]])
        fig2.add_trace(go.Scatter(x=YEARS6, y=ENERGY6, name="總能源 (GWh)",
                                  fill="tozeroy", fillcolor="rgba(24,95,165,0.08)",
                                  line=dict(color=BLUE, width=2)), secondary_y=False)
        fig2.add_trace(go.Scatter(x=YEARS6, y=RENEW6, name="再生能源 %",
                                  line=dict(color=GREEN, width=2, dash="dash"),
                                  mode="lines+markers"), secondary_y=True)
        fig2.add_hline(y=60, line_dash="dot", line_color=GREEN,
                       annotation_text="2030 目標 60%",
                       secondary_y=True)
        fig2.update_layout(height=320, margin=dict(l=0,r=0,t=10,b=0),
                           legend=dict(orientation="h", y=-0.2))
        fig2.update_yaxes(title_text="GWh", secondary_y=False)
        fig2.update_yaxes(title_text="再生能源 %", secondary_y=True)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown("""<div class="story-box warn">
<h4>關鍵洞察</h4>
能源需求五年成長 +45%，再生能源僅達 14.1%。
已簽署 2.9 GW PPA，但預估需 15 GW 才能達成 2030 目標。
</div>""", unsafe_allow_html=True)

    # Target bars
    st.markdown("### 🎯 2030 目標達成進度")
    targets = [
        ("再生電力（目標 60%）",          14.1/60,   "14.1% — 達成 24%",   BLUE),
        ("單位 GHG 減量（目標 −30%）",    0.02,      "+19% — 方向錯誤",     RED),
        ("供應商 ISO 14064 驗證（100%）", 0.90,      "90% — 進行中",        AMBER),
        ("供應商節能（1,500 GWh）",       1026/1500, "1,026 GWh — 68%",    PURPLE),
        ("廢棄物回收率（100%）",          0.97,      "97% — 接近達標",      GREEN),
        ("管理職女性比（目標 18%）",      14.6/18,   "14.6% — 達成 81%",   TEAL),
    ]
    for label, pct, note, color in targets:
        c1, c2, c3 = st.columns([3, 6, 2])
        c1.markdown(f"<small>{label}</small>", unsafe_allow_html=True)
        c2.progress(min(pct, 1.0))
        c3.markdown(f"<small style='color:{color}'>{note}</small>",
                    unsafe_allow_html=True)

    st.markdown("""<div class="story-box challenge" style="margin-top:1rem">
<h4>重大缺口</h4>
單位 GHG 排放目標（2030 年較 2020 年減少 30%）在 2024 年<strong>朝錯誤方向移動
（+19%）</strong>。先進製程（3nm、2nm）量產期間，每片晶圓能耗異常偏高。若不加速
再生能源採購，此目標在結構上已無法達成。
</div>""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────
# 🌍 環境指標
# ──────────────────────────────────────────────────────────────────────
elif page == "🌍 環境指標":
    st.markdown("## 🌍 環境指標")

    tab1, tab2, tab3 = st.tabs(["🏭 溫室氣體", "⚡ 能源", "📊 碳強度"])

    with tab1:
        st.markdown("### 溫室氣體排放 2020–2024")
        df_ghg = pd.DataFrame({
            "年度": YEARS,
            "Scope 1": SCOPE1,
            "Scope 2 (MB)": SCOPE2,
            "Scope 3 (部分)": SCOPE3,
            "合計": TOTAL_GHG,
        })
        fig = px.bar(df_ghg, x="年度",
                     y=["Scope 1", "Scope 2 (MB)", "Scope 3 (部分)"],
                     color_discrete_sequence=[GREEN, BLUE, AMBER],
                     barmode="stack", height=400,
                     labels={"value": "百萬 tCO₂e", "variable": "範疇"})
        fig.update_layout(margin=dict(l=0,r=0,t=10,b=0))
        st.plotly_chart(fig, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        col1.metric("2024 Scope 1", "1.83M tCO₂e", "−1.0% vs 2023")
        col2.metric("2024 Scope 2 (MB)", "10.96M tCO₂e", "+7.6% vs 2023")
        col3.metric("2024 Scope 3 (部分)", "8.11M tCO₂e", "+9.9% vs 2023")

        st.markdown("""<div class="story-box challenge">
<h4>挑戰 — Scope 2 電力是核心問題</h4>
Scope 2 佔總排放 52%，且是成長最快的排放源（2020 年以來 +47%）。
此單一變數決定 TSMC 所有 2030 氣候目標能否達成。
</div>""", unsafe_allow_html=True)

    with tab2:
        st.markdown("### 能源消耗與再生能源 2019–2024")
        fig2 = make_subplots(specs=[[{"secondary_y": True}]])
        fig2.add_trace(go.Bar(x=YEARS6, y=ENERGY6, name="總能源 (GWh)",
                              marker_color=BLUE_MID, opacity=0.7), secondary_y=False)
        fig2.add_trace(go.Scatter(x=YEARS6, y=RENEW6, name="再生能源 %",
                                  line=dict(color=GREEN, width=3),
                                  mode="lines+markers+text",
                                  text=[f"{v}%" for v in RENEW6],
                                  textposition="top center"), secondary_y=True)
        fig2.add_hline(y=60, line_dash="dot", line_color=GREEN,
                       annotation_text="RE100 2030 目標：60%", secondary_y=True)
        fig2.update_layout(height=420, margin=dict(l=0,r=0,t=30,b=0))
        fig2.update_yaxes(title_text="GWh", secondary_y=False)
        fig2.update_yaxes(title_text="%", range=[0, 80], secondary_y=True)
        st.plotly_chart(fig2, use_container_width=True)

        st.markdown("""<div class="story-box warn">
<h4>RE100 缺口</h4>
2024 年再生能源佔比 14.1%，距離 2030 年 60% 目標仍需新增約 4 GW PPA/年。
TSMC 已簽署 2.9 GW，預估需求約 15 GW。
</div>""", unsafe_allow_html=True)

    with tab3:
        st.markdown("### 碳強度 2020–2024")
        colors = [BLUE_MID]*4 + [BLUE]
        fig3 = go.Figure(go.Bar(x=YEARS, y=INTENSITY,
                                marker_color=colors,
                                text=INTENSITY,
                                textposition="outside"))
        fig3.update_layout(height=380, yaxis_title="tCO₂e / USD 1M 營收",
                           margin=dict(l=0,r=0,t=10,b=0))
        st.plotly_chart(fig3, use_container_width=True)

        pct = round((INTENSITY[-1]-INTENSITY[0])/INTENSITY[0]*100, 1)
        st.markdown(f"""<div class="story-box recommend">
<h4>部分脫鉤確認</h4>
碳強度從 2020 年 278 降至 2024 年 237 tCO₂e/$1M（改善 {abs(pct):.0f}%）。
營收 CAGR +18%，GHG CAGR +13% — 相對脫鉤成立，但絕對排放仍上升 +65%。
</div>""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────
# 👥 社會指標
# ──────────────────────────────────────────────────────────────────────
elif page == "👥 社會指標":
    st.markdown("## 👥 社會指標 2020–2024")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**員工人數（千人）**")
        fig = go.Figure(go.Scatter(
            x=YEARS, y=EMPLOYEES, mode="lines+markers+text",
            text=[f"{v}k" for v in EMPLOYEES],
            textposition="top center",
            line=dict(color=PURPLE, width=3),
            fill="tozeroy", fillcolor="rgba(83,74,183,0.08)"))
        fig.update_layout(height=280, margin=dict(l=0,r=0,t=10,b=0),
                          yaxis_title="千人")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("**每人訓練時數（時/人）**")
        fig2 = go.Figure(go.Bar(
            x=YEARS, y=TRAIN_HRS,
            marker_color=AMBER,
            text=TRAIN_HRS, textposition="outside"))
        fig2.update_layout(height=280, margin=dict(l=0,r=0,t=10,b=0),
                           yaxis_title="時/人")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("**管理職女性比例（%）**")
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=YEARS, y=WOMEN_MGMT, mode="lines+markers",
                              line=dict(color=TEAL, width=3),
                              name="管理職女性 %",
                              fill="tozeroy",
                              fillcolor="rgba(15,110,86,0.08)"))
    fig3.add_hline(y=18, line_dash="dot", line_color=TEAL,
                   annotation_text="2030 目標：18%")
    fig3.add_hline(y=20, line_dash="dot", line_color=GREEN,
                   annotation_text="2035 目標：20%")
    fig3.update_layout(height=280, margin=dict(l=0,r=0,t=10,b=0),
                       yaxis=dict(range=[10, 24], title="%"))
    st.plotly_chart(fig3, use_container_width=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("員工總數", "84,512 人", "+10.5% vs 2023")
    c2.metric("訓練時數", "100.5 時/人", "+17.7% vs 2023")
    c3.metric("管理職女性", "14.6%", "+0.5 pp vs 2023")
    c4.metric("TRIR 安全率", "0.156", "每千人")

    st.markdown("""<div class="story-box recommend">
<h4>正面訊號 — 訓練投資翻倍</h4>
訓練時數從 2020 年 49 小時增至 2024 年 100.5 小時/人，是人才留任品質的領先指標。
員工人數成長 +49%，支持美國、日本、德國的全球擴廠計畫。
</div>""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────
# 🏛️ 治理指標
# ──────────────────────────────────────────────────────────────────────
elif page == "🏛️ 治理指標":
    st.markdown("## 🏛️ 治理指標 — 揭露品質評估")

    st.markdown("### 📋 ESG 揭露品質交通燈（2024）")
    st.markdown("*38 項 KPI 評估 · 保證機構：DNV Business Assurance Co. Ltd.*")

    disclosure = [
        ("Scope 1 & 2 排放",  "green", "已揭露 + DNV 保證"),
        ("董事會結構",          "green", "完整揭露"),
        ("客戶信任度",          "green", "96%（2024）"),
        ("用水量",              "green", "已揭露"),
        ("供應商稽核",          "green", "70 家（100%）"),
        ("TRIR 安全率",         "green", "0.156 / 千人"),
        ("Scope 3 排放",        "amber", "僅部分類別"),
        ("女性員工比例",        "amber", "僅管理層"),
        ("碳強度",              "amber", "僅營收基礎"),
        ("薪資性別差距",        "red",   "未揭露"),
        ("CEO 薪酬比率",        "red",   "未揭露"),
        ("員工離職率",          "red",   "未揭露"),
    ]

    cols = st.columns(3)
    for i, (name, status, detail) in enumerate(disclosure):
        css = {"green": "tl-g", "amber": "tl-a", "red": "tl-r"}[status]
        icon = {"green": "✅", "amber": "⚠️", "red": "❌"}[status]
        with cols[i % 3]:
            st.markdown(f"""
            <div class="tl-tile {css}" style="margin-bottom:8px">
              <strong>{icon} {name}</strong><br>
              <small>{detail}</small>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    g_count = sum(1 for _,s,_ in disclosure if s=="green")
    a_count = sum(1 for _,s,_ in disclosure if s=="amber")
    r_count = sum(1 for _,s,_ in disclosure if s=="red")
    score   = round((g_count*100 + a_count*60) / len(disclosure), 0)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("✅ 完整揭露", f"{g_count} 項")
    c2.metric("⚠️ 部分揭露", f"{a_count} 項")
    c3.metric("❌ 未揭露",   f"{r_count} 項")
    c4.metric("整體評分",    f"{score:.0f}/100", "等級 B")

    st.markdown("""<div class="story-box challenge">
<h4>揭露缺口 — DJSI 與 MSCI 風險</h4>
薪資性別差距、CEO 薪酬比率、自願離職率三項 KPI 未揭露。
此三項為 DJSI 世界指數成員及 MSCI ESG AAA 評級的標準要求，
已被標記為 2025 年度評估「需改善」項目。
</div>""", unsafe_allow_html=True)

    st.markdown("### 🏢 董事會結構（2024）")
    bc1, bc2, bc3, bc4 = st.columns(4)
    bc1.metric("董事總人數",  "10 人")
    bc2.metric("獨立董事",    "70%（7/10）")
    bc3.metric("女性董事",    "20%（2/10）")
    bc4.metric("ESG 連結薪酬","TSI 機制")


# ──────────────────────────────────────────────────────────────────────
# 📈 GHG 與營收
# ──────────────────────────────────────────────────────────────────────
elif page == "📈 GHG 與營收":
    st.markdown("## 📈 GHG 排放與營收關聯分析")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**營收 vs 總 GHG 指數化（2020 = 100）**")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=YEARS, y=REV_IDX, name="營收",
                                 line=dict(color=BLUE, width=3),
                                 mode="lines+markers"))
        fig.add_trace(go.Scatter(x=YEARS, y=GHG_IDX, name="總 GHG",
                                 line=dict(color=AMBER, width=3, dash="dash"),
                                 mode="lines+markers"))
        fig.add_hline(y=100, line_dash="dot", line_color=GRAY,
                      annotation_text="基準年 2020 = 100")
        fig.update_layout(height=340, margin=dict(l=0,r=0,t=10,b=0),
                          yaxis_title="指數（2020=100）",
                          legend=dict(orientation="h", y=-0.15))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("""<div class="story-box warn">
<h4>部分脫鉤 — 核心敘事</h4>
營收 CAGR +18% vs GHG CAGR +13%（2020–2024）。<br>
碳強度下降 15%，但絕對排放上升 +65%。<br>
SBTi 1.5°C 路徑要求 2025 年起絕對減量。
</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("**排放範疇分解 vs 營收（2020–2024）**")
        fig2 = make_subplots(specs=[[{"secondary_y": True}]])
        fig2.add_trace(go.Bar(x=YEARS, y=SCOPE1, name="Scope 1",
                              marker_color=GREEN), secondary_y=False)
        fig2.add_trace(go.Bar(x=YEARS, y=SCOPE2, name="Scope 2",
                              marker_color=BLUE), secondary_y=False)
        fig2.add_trace(go.Bar(x=YEARS, y=SCOPE3, name="Scope 3",
                              marker_color=AMBER), secondary_y=False)
        fig2.add_trace(go.Scatter(x=YEARS, y=REVENUE, name="營收 $B",
                                  line=dict(color=PURPLE, width=3),
                                  mode="lines+markers"), secondary_y=True)
        fig2.update_layout(barmode="stack", height=340,
                           margin=dict(l=0,r=0,t=10,b=0),
                           legend=dict(orientation="h", y=-0.15))
        fig2.update_yaxes(title_text="百萬 tCO₂e", secondary_y=False)
        fig2.update_yaxes(title_text="USD 十億元", secondary_y=True)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown("""<div class="story-box challenge">
<h4>電力問題</h4>
Scope 2 佔總 GHG 52%，自 2020 年成長 +47%（達 10.96M tCO₂e）。
TSMC 已簽署 2.9 GW PPA，預估需要 15 GW 才能達成 2030 年 60% 目標。
</div>""", unsafe_allow_html=True)

    st.markdown("### 📊 歷年趨勢數據表")
    df = pd.DataFrame({
        "年度"            : YEARS,
        "營收（$B）"      : REVENUE,
        "Scope 1（M tCO₂e）": SCOPE1,
        "Scope 2 MB（M tCO₂e）": SCOPE2,
        "Scope 3（M tCO₂e）": SCOPE3,
        "總 GHG（M tCO₂e）" : TOTAL_GHG,
        "碳強度（tCO₂e/$M）": INTENSITY,
        "營收指數"        : REV_IDX,
        "GHG 指數"        : GHG_IDX,
    })
    st.dataframe(df.set_index("年度"), use_container_width=True)


# ──────────────────────────────────────────────────────────────────────
# ⚠️ 重大性分析
# ──────────────────────────────────────────────────────────────────────
elif page == "⚠️ 重大性分析":
    st.markdown("## ⚠️ 重大性分析（TDDM，2024）")
    st.markdown("*動態雙重重大性分析 · 1,693 名利害關係人受訪 · 每季向董事會報告*")

    materiality = [
        ("氣候與能源",        "high",   "RE100 缺口是 SBTi 最大風險。14.1% vs 60% 目標。"),
        ("創新管理",          "high",   "技術領先直接驅動營收。3nm/2nm 路線圖是護城河。"),
        ("人才吸引與留任",    "high",   "51 個國籍、84,512 名員工。全球擴廠加劇人才風險。"),
        ("永續供應鏈",        "high",   "Scope 3 類別一是最大未揭露排放源。70 家供應商稽核。"),
        ("水資源管理",        "high",   "亞利桑那和熊本廠面臨 2030 年前物理缺水風險。"),
        ("循環資源",          "medium", "97% 廢棄物回收率。2024 年台中零廢棄製造中心開幕。"),
        ("職業安全",          "medium", "TRIR 0.156/千人。建廠意外事故後續審查進行中。"),
        ("職場共融",          "medium", "管理職女性 14.6%。Inclusion Champion 計畫 149,565 人。"),
        ("空氣污染防治",      "medium", "VOC −99%；NOx −40%（低溫燃燒新技術）。"),
        ("產品品質",          "lower",  "2024 年零產品召回。292 項新測試方法導入。"),
        ("客戶關係",          "lower",  "信任滿意度 96%。522 家客戶、288 種製程技術。"),
        ("社會影響",          "lower",  "NT$24.4 億社會投入。139 萬受益人。SDG 4、7、9。"),
    ]

    css_map = {"high": "mat-h", "medium": "mat-m", "lower": "mat-l"}
    label_map = {"high": "🔴 高度重大", "medium": "🟡 中度重大", "lower": "🟢 較低重大"}

    for priority_level in ["high", "medium", "lower"]:
        items = [(n, d) for n, p, d in materiality if p == priority_level]
        st.markdown(f"#### {label_map[priority_level]}")
        cols = st.columns(3)
        for i, (name, desc) in enumerate(items):
            with cols[i % 3]:
                st.markdown(f"""
                <div class="{css_map[priority_level]}" style="margin-bottom:8px;min-height:80px">
                  <div class="mat-title">{name}</div>
                  <div class="mat-desc">{desc}</div>
                </div>""", unsafe_allow_html=True)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🚨 策略挑戰")
        challenges = [
            ("1 — 電力去碳速度",
             "能源需求每年成長 +8%。達成目標需每年新增約 4 GW PPA，但 TSMC 迄今僅簽署 2.9 GW。"),
            ("2 — Scope 3 透明度",
             "僅揭露部分類別。Bloomberg/CDP 估計完整 S3 約 15.1M tCO₂e。SBTi 要求 2026 年前完整揭露。"),
            ("3 — 治理揭露缺口",
             "薪資性別差距、CEO 薪酬比率、離職率未揭露。DJSI 世界指數和 MSCI AAA 均標記為 2025 年改善項目。"),
            ("4 — 新廠水資源風險",
             "亞利桑那和熊本廠面臨物理缺水風險。2024 年熊本恢復 500 萬立方公尺 — 尚未系統化。"),
        ]
        for title, desc in challenges:
            st.markdown(f"""<div class="story-box challenge" style="margin-bottom:10px">
<h4>{title}</h4>{desc}</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("### ✅ 建議行動")
        recommendations = [
            ("1 — 每年 PPA 採購目標 ≥4 GW",
             "發布具約束力的年度採購承諾，並於 2026 年前最大化台灣各廠屋頂太陽能。現況軌跡僅能達到 2030 年 ~22% 再生能源。"),
            ("2 — 2026 年前完整 Scope 3 清冊",
             "涵蓋 GHG 議定書 15 個類別。以類別 11（已售產品使用）為核心敘事：「每度電生產節省 4.28 度電」是強而有力的差異化揭露。"),
            ("3 — 2025 年報補齊治理數據",
             "薪資性別差距、CEO 薪酬比率、自願離職率已在內部追蹤 — 揭露是政策決定，而非數據問題。"),
            ("4 — 董事會核准絕對排放上限",
             "將 Scope 1+2 設定在 2024 年水準（約 11.1M tCO₂e）。強制新廠從投產起採用再生能源。傳遞可信的 SBTi 1.5°C 訊號。"),
        ]
        for title, desc in recommendations:
            st.markdown(f"""<div class="story-box recommend" style="margin-bottom:10px">
<h4>{title}</h4>{desc}</div>""", unsafe_allow_html=True)

# ── 頁尾 ──────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<small style="color:#9E9E9E">
資料來源：TSMC 2022、2023、2024 永續報告書（DNV Business Assurance Co. Ltd. 保證）·
年報（SEC Form 20-F）· SAM 503 ESG Analytics · Illinois Tech Stuart Business School ·
所有金額以美元計 · Scope 3 僅涵蓋 TSMC 已揭露之部分類別
</small>
""", unsafe_allow_html=True)
