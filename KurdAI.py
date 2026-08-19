import streamlit as st
from google import genai

st.set_page_config(page_title="KurdAI Assistant", page_icon="🤖")
st.title("🤖 KurdAI")

# Place your API key from Google AI Studio here
client = genai.Client(api_key="AQ.Ab8RN6LbCWAPpGuht4Ei3WMw-CND6dyMiZK9Nnl2CuxUGZsJhQ")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=user_prompt,
                )
                bot_reply = response.text
            except Exception as e:
                bot_reply = f"Error: {e}"

            st.markdown(bot_reply)

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})