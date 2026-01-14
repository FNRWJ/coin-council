import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# 1. 페이지 기본 설정 및 디자인 (Favicon, Layout)
st.set_page_config(
    page_title="Coin Council AI | AI 자산관리",
    page_icon="🪙",
    layout="wide"
)

# 커스텀 CSS로 '전문 앱' 느낌 주기
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007BFF; color: white; }
    .stMetric { background-color: white; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# 2. 사이드바 - 네비게이션 및 계정 관리
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2091/2091665.png", width=100)
    st.title("Coin Council")
    st.write(f"🎉 **{datetime.now().strftime('%Y-%m-%d')}**")
    st.divider()
    
    menu = st.radio("메뉴", ["📈 실시간 대시보드", "🤖 AI 이사회 설정", "🔐 거래소 보안연결", "📜 매매 기록"])
    
    st.divider()
    st.info("프리미엄 플랜 사용 중")

# 3. 메인 콘텐츠 - 메뉴별 화면 구성
if menu == "📈 실시간 대시보드":
    st.title("📈 실시간 자산 현황")
    
    # 지표 요약
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("총 자산", "12,450,000 원", "+2.5%")
    col2.metric("보유 비트코인", "0.125 BTC", "-0.4%")
    col3.metric("오늘의 수익", "345,000 원", "12%")
    col4.metric("AI 이사회 상태", "가동 중", "Running")

    # 차트 (가상 데이터)
    st.write("### 수익률 추이")
    chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['BTC', 'ETH', 'SOL'])
    st.line_chart(chart_data)

elif menu == "🤖 AI 이사회 설정":
    st.title("🤖 AI 이사회 구성")
    st.write("어떤 AI의 조언을 듣고 매매할지 결정하세요.")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("Gemini")
        st.caption("Google의 기술 분석 전문")
        st.toggle("활성화", value=True, key="gen")
    with c2:
        st.subheader("GPT-4o")
        st.caption("OpenAI의 전략/심리 전문")
        st.toggle("활성화", value=True, key="gpt")
    with c3:
        st.subheader("Grok-1")
        st.caption("X(트위터) 실시간 트렌드 전문")
        st.toggle("활성화", value=False, key="grok")

    st.divider()
    st.write("### 매매 전략 설정")
    target = st.slider("목표 수익률 (%)", 1, 50, 5)
    st.select_slider("공격성", options=["안전", "중립", "공격적"])

elif menu == "🔐 거래소 보안연결":
    st.title("🔐 거래소 API 보안 연결")
    st.warning("API 키는 암호화되어 안전하게 관리됩니다.")
    
    exch = st.selectbox("거래소 선택", ["Upbit", "Binance", "Bithumb"])
    a_key = st.text_input("Access Key", type="password")
    s_key = st.text_input("Secret Key", type="password")
    
    if st.button("연결 및 인증하기"):
        with st.spinner("연결 중..."):
            time.sleep(1.5)
            st.success(f"{exch} 계정이 성공적으로 연결되었습니다.")

elif menu == "📜 매매 기록":
    st.title("📜 AI 매매 타임라인")
    # 가상 매매 데이터
    history = pd.DataFrame({
        '시간': ['14:20:05', '12:10:30', '09:05:12'],
        '종목': ['BTC', 'ETH', 'SOL'],
        '결정': ['매수', '매수', '매도'],
        '이유': ['Gemini/GPT 합의', 'Grok 트렌드 포착', '목표가 도달'],
        '수익률': ['+1.2%', '+0.5%', '+3.4%']
    })
    st.table(history)

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 Coin Council AI. All rights reserved.")