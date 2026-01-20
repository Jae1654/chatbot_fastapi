import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(page_title="LLM Chatbot", page_icon="💬")
st.title("LLM Chatbot (with Memory)")

if "messages" not in st.session_state:
    st.session_state["messages"] = []  # [{"role": "user"/"assistant", "content": "..."}]

# 기존 대화 렌더링
for m in st.session_state["messages"]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# 새 입력
user_input = st.chat_input("메시지를 입력하세요")

if user_input:
    # 1) UI에 유저 메시지 추가
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2) FastAPI 호출 (history 포함)
    payload = {
        "message": user_input,
        "history": st.session_state["messages"][:-1],  # 방금 user_input은 message로 따로 보내니 history에는 제외
    }

    with st.chat_message("assistant"):
        with st.spinner("생성 중..."):
            res = requests.post(API_URL, json=payload, timeout=60)

            if res.status_code == 200:
                answer = res.json()["answer"]
                st.markdown(answer)
                st.session_state["messages"].append({"role": "assistant", "content": answer})
            else:
                err = f"에러: {res.text}"
                st.error(err)
                st.session_state["messages"].append({"role": "assistant", "content": err})
