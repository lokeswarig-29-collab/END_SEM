import streamlit as st
from LangChainAgent import get_response

st.set_page_config(page_title="LangChain AI Agent", page_icon="🤖", layout="centered")
st.title("🤖 LangChain AI Agent")
st.caption("Ask a question, search the web, or calculate an expression.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About this project")
    st.write("LLM: Groq")
    st.write("Agent framework: LangChain")
    st.write("Tools: DuckDuckGo Search and Calculator")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your question here...")
if prompt:
    history = list(st.session_state.messages)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("The AI agent is thinking..."):
            try:
                answer = get_response(prompt, chat_history=history)
            except Exception as exc:
                answer = f"Sorry, something went wrong: {exc}"
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
