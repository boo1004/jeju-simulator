import streamlit as st
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# 🔤 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'   # Windows
# plt.rcParams['font.family'] = 'AppleGothic'   # MacOS
# plt.rcParams['font.family'] = 'NanumGothic'   # Linux (Nanum 폰트 설치 필요)
plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(page_title="제주 소상공인 순이익 시뮬레이터", layout="wide")
st.title("💰 제주 소상공인 순이익 시뮬레이터")
st.markdown("제주 관광/임대료 반영 + 시간대별 매출 기여도 분석까지 포함한 최종 버전")

# ----------------------------
# 📊 기본 입력값
# ----------------------------
st.sidebar.header("📊 기본 정보 입력")
sales = st.sidebar.number_input("월 매출 (만원)", 500, 5000, 2000, step=100)
rent = st.sidebar.number_input("임대료 (만원)", 50, 500, 150, step=10)
labor = st.sidebar.number_input("인건비 (만원)", 50, 1000, 300, step=10)
food_cost_rate = st.sidebar.slider("원가율(%)", 10, 90, 40)
utility = st.sidebar.number_input("공과금 (만원)", 10, 200, 50, step=5)
platform_fee_rate = st.sidebar.slider("배달앱/플랫폼 수수료율(%)", 0, 30, 10)
season = st.sidebar.selectbox("계절", ["봄", "여름", "가을", "겨울"])

# ----------------------------
# 💵 순이익 계산
# ----------------------------
season_factor = {"봄":1.0, "여름":1.3, "가을":1.1, "겨울":0.9}[season]
revenue = sales * season_factor
food_cost = revenue * (food_cost_rate/100)
platform_fee = revenue * (platform_fee_rate/100)
profit = revenue - (rent + labor + food_cost + utility + platform_fee)

# ----------------------------
# 📌 결과 출력
# ----------------------------
col1, col2 = st.columns(2)
with col1:
    st.metric("💵 예상 매출", f"{revenue:,.0f} 만원")
    st.metric("🧾 총 비용", f"{(rent+labor+food_cost+utility+platform_fee):,.0f} 만원")
with col2:
    st.metric("✅ 예상 순이익", f"{profit:,.0f} 만원", f"{(profit/revenue)*100:.1f}%")

# ----------------------------
# 업종별 비교
# ----------------------------
st.subheader("📌 업종별 원가율 비교")
industry = {"카페": 35, "분식점": 45, "횟집": 55, "편의점": 75}
df = pd.DataFrame({
    "업종": list(industry.keys()),
    "예상 순이익(만원)": [revenue - (rent + labor + revenue*(v/100) + utility + platform_fee) 
                        for v in industry.values()]
})
st.bar_chart(df.set_index("업종"))

# ----------------------------
# 시간대별 매출 기여도 분석
# ----------------------------
st.header("⏰ 시간대별 매출 기여도 분석")

times = ["아침(6-10)", "점심(11-14)", "오후(15-17)", "저녁(18-21)", "야간(22-02)"]
sales_time = np.random.randint(100, 500, size=len(times))
costs_time = sales_time * np.random.uniform(0.4, 0.7, size=len(times))
profit_time = sales_time - costs_time
contrib_index = (profit_time / profit_time.sum()) * 100

# 1. 원형 시계 차트
fig = go.Figure(data=[go.Pie(
    labels=times,
    values=contrib_index,
    hole=0.4,
    textinfo="label+percent",
    insidetextorientation="radial"
)])
fig.update_traces(marker=dict(line=dict(color='#000000', width=2)))
fig.update_layout(title="🕒 시간대별 순이익 기여도 (원형 시계 차트)")
st.plotly_chart(fig, use_container_width=True)

# 2. 요일 × 시간대 히트맵
st.subheader("📅 요일별 시간대 매출 히트맵")
pattern = np.random.randint(50, 500, size=(7, len(times)))
fig2, ax = plt.subplots(figsize=(8, 4))
im = ax.imshow(pattern, cmap="YlOrRd")
ax.set_xticks(np.arange(len(times)))
ax.set_xticklabels(times, fontsize=10)
ax.set_yticks(np.arange(7))
ax.set_yticklabels(["월","화","수","목","금","토","일"], fontsize=10)
plt.colorbar(im)
st.pyplot(fig2)

# 3. 슬라이더로 특정 시간대 선택
st.subheader("🎮 특정 시간대 선택 분석")
selected_time = st.slider("시간대 선택 (0=아침, 4=야간)", 0, len(times)-1, 1)
st.write(f"👉 선택한 시간대: **{times[selected_time]}**")
st.metric("매출(단위:천원)", f"{sales_time[selected_time]:,.0f}")
st.metric("순이익(단위:천원)", f"{profit_time[selected_time]:,.0f}")
st.metric("기여도 지수(%)", f"{contrib_index[selected_time]:.1f}%")
