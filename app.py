import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="IA Roblox Pro", page_icon="🤖")
st.title("🤖 Asistente de IA para Roblox")

# La clave se configurará después en los 'Secrets' de Streamlit
api_key = st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.error("API Key no configurada. Por favor, añádela en los Settings de Streamlit.")
else:
    genai.configure(api_key=api_key)
    model = genai.generativeai.GenerativeModel("gemini-2.5-flash")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("¿Qué script necesitas?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            response = model.generate_content(prompt)
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
