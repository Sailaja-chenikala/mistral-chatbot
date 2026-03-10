import streamlit as st  
from mistralai import Mistral
import os 
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("MISTRAL_API_KEY")

client = Mistral(api_key=api_key)
print(api_key)
st.set_page_config(page_title="chatbot", layout="centered")
st.title("Mistral Chatbot")


if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role":"system","content":"act like an expert java developer and answer the question in detail."}
]

for msg in st.session_state.chat_history[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("ask me anything about java programming")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.chat_history.append({"role":"user","content":user_input})

    response = client.chat.complete(
        model="mistral-small-latest",
        messages=st.session_state.chat_history,
        temperature=0.5,
        max_tokens=800
    )

    ai_reply = response.choices[0].message.content
    st.chat_message("assistant").markdown(ai_reply)

    st.session_state.chat_history.append({"role":"assistant","content":ai_reply})