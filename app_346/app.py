import streamlit as st

# 1. 페이지 레이아웃 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# 2. 강력한 스타일 커스텀 (CSS) - 사진 디자인 재현
st.markdown("""
    <style>
    /* 전체 배경색 흰색 */
    .stApp { background-color: #FFFFFF; }
    
    /* 제목 및 설명 중앙 정렬 */
    h1 { text-align: center; color: #333; font-weight: 800; margin-bottom: 5px; }
    .stCaption { text-align: center; font-size: 1rem; margin-bottom: 2rem; }

    /* 좌우 카드 섹션 디자인 */
    [data-testid="stVerticalBlock"] > div:nth-child(3) > div {
        background-color: #fdfdfd;
        border: 1px solid #eeeeee;
        border-radius: 10px;
        padding: 20px;
    }

    /* 숫자 입력기 옆의 + / - 버튼 숨기기 */
    button[step="1"], button[step="1000"] { display: none !important; }
    div[data-baseweb="input"] { border-radius: 5px !important; border: 1px solid #e0e0e0 !important; }

    /* 슬라이더 주황색 고정 (박스 현상 제거) */
    .stSlider [data-baseweb="slider"] { height: 10px !important; }
    .stSlider [data-baseweb="slider"] > div > div { background-color: #FF7F27 !important; }
    .stSlider [role="slider"] { background-color: #FF7F27 !important; width: 15px; height: 15px; border: none; }

    /* 결과창(오른쪽) 배경색 */
    div[data-testid="stTextInput"] input:disabled {
        background-color: #F8F9FA !important;
        color: #333333 !important;
        border: 1px solid #e0e0e0 !important;
    }

    /* 하단 버튼 디자인 */
    .stButton > button {
        height: 3.5rem !important;
        border-radius: 8px !important;
        font-weight: bold !important;
        font-size: 1.1rem !important;
        border: none !important;
    }
    
    /* Submit 버튼: 선명한 주황색 */
    div[data-testid="column"]:nth-child(2) button {
        background-color: #FF7F27 !important;
        color: white !important;
    }
    
    /* Clear 버튼: 연한 회색 */
    div[data-testid="column"]:nth-child(1) button {
        background-color: #E9ECEF !important;
        color: #495057 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 타이틀
st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 4. 메인 콘텐츠 (2단 구성)
col1, col2 = st.columns(2)

with col1:
    # 입력 구역
    total_amount = st.number_input("총 금액 (원)", value=100000)
    num_people = st.number_input("인원 수 (명)", value=4)
    tip_pct = st.slider("팁/서비스 비율 (%)", 0, 20, 10)

# 계산 로직
total_res = int(total_amount * (1 + tip_pct / 100))
per_person = int(total_res / num_people)

with col2:
    # 결과 구역
    st.text_input("1인당 금액 (원)", value=f"{per_person:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{total_res:,}", disabled=True)

st.write(" ") # 간격

# 5. 하단 버튼 (정확히 아래에 배치)
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    if st.button("Clear"):
        st.rerun()
with btn_col2:
    if st.button("Submit"):
        st.balloons()