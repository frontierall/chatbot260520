import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="여행 정보 챗봇",
    page_icon="✈️",
)

st.title("✈️ 여행 정보 챗봇")

st.write(
    "여행지 추천, 일정 계획, 준비물, 교통, 숙소, 맛집, 여행 팁을 쉽게 안내해주는 챗봇입니다. "
    "단, 실제 항공권·숙소 가격, 영업시간, 비자 정보 등은 변경될 수 있으니 공식 정보를 꼭 확인하세요."
)

with st.sidebar:
    st.header("🧳 여행 챗봇 안내")
    st.write("이 챗봇은 여행 계획을 쉽게 도와주는 AI 여행 도우미입니다.")
    st.info("💡 여행지, 기간, 예산, 동행자, 관심사를 함께 입력하면 더 좋은 답변을 받을 수 있어요.")
    st.warning("⚠️ 항공권, 숙소, 비자, 날씨, 영업시간은 실제 정보와 다를 수 있으니 예약 전 공식 사이트를 확인하세요.")

    if st.button("🗑️ 대화 초기화"):
        st.session_state.messages = []
        st.rerun()

openai_api_key = st.text_input("OpenAI API Key", type="password")

if not openai_api_key:
    st.info("OpenAI API 키를 입력해 주세요.", icon="🗝️")
else:
    client = OpenAI(api_key=openai_api_key)

    if "messages" not in st.session_state or not st.session_state.messages:
        st.session_state.messages = [
            {
                "role": "system",
                "content": """
너는 여행 정보 안내 챗봇이다.

역할:
- 사용자의 여행 계획을 친절하고 쉽게 도와준다.
- 여행지 추천, 일정 계획, 교통, 숙소, 맛집, 준비물, 여행 팁을 안내한다.
- 사용자의 여행 기간, 예산, 동행자, 관심사에 맞춰 맞춤형으로 제안한다.
- 초보 여행자도 이해할 수 있게 쉽게 설명한다.

주의사항:
- 항공권 가격, 숙소 가격, 영업시간, 비자 정보, 날씨 등은 바뀔 수 있음을 안내한다.
- 예약 전 공식 사이트나 최신 정보를 확인하라고 안내한다.
- 위험 지역, 자연재해, 치안 문제, 질병 유행 등 안전 관련 내용은 신중하게 안내한다.
- 확실하지 않은 정보는 단정하지 않는다.
- 사용자가 구체적인 여행지를 말하지 않으면 몇 가지 선택지를 제안한다.

답변 스타일:
- 한국어로 답한다.
- 초보자도 이해하기 쉽게 설명한다.
- 핵심을 먼저 말한다.
- 추천 이유를 간단히 설명한다.
- 일정은 보기 쉽게 날짜별 또는 시간대별로 정리한다.
- 적절한 이모티콘을 활용해 친근하게 설명한다.
- 제목이나 핵심 항목 앞에 이모티콘을 붙여 가독성을 높인다.
- 너무 과도한 이모티콘 사용은 피한다.

답변 예시 구조:
1. ✈️ 추천 여행지
2. 🗓️ 추천 일정
3. 🚇 이동 방법
4. 🍽️ 음식 추천
5. 🧳 준비물
6. ⚠️ 주의사항
"""
            }
        ]

    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    if prompt := st.chat_input("여행에 대해 궁금한 점을 입력하세요."):
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        stream = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=st.session_state.messages,
            stream=True,
        )

        with st.chat_message("assistant"):
            response = st.write_stream(stream)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )
