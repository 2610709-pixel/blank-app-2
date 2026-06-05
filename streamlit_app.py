import streamlit as st

# 웹 앱 제목 설정
st.title("🎢 놀이기구 탑승 가능 여부 확인기")
st.write("본인의 키를 입력하면 탑승 가능 여부를 알려드립니다.")

# 세련된 선으로 구획 나누기
st.divider()

# 사용자로부터 키 입력 받기 (기본값 150, 최소 0, 최대 250)
height = st.number_input(
    "키를 입력하세요 (cm):", 
    min_value=0, 
    max_value=250, 
    value=150, 
    step=1
)

# 확인 버튼 생성
if st.button("탑승 여부 확인하기"):
    # 조건문 적용 (이전 코드에서 최적화된 버전)
    if 100 <= height < 195:
        st.success(f"🟢 입력하신 키: {height}cm — **탑승 가능합니다!** 즐거운 시간 보내세요. 🎉")
    else:
        st.error(f"🔴 입력하신 키: {height}cm — **탑승 불가합니다.** 안전을 위해 제한된 범위(100cm~194cm)를 확인해 주세요. 🚫")

