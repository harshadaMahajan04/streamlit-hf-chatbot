import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="HF Chatbot", page_icon="🤖")
st.title("🤖 Open Source Chatbot (Hugging Face)")

@st.cache_resource
def load_model():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_length=256,
        temperature=0.3
    )

llm = load_model()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    prompt = f"Answer clearly:\nQuestion: {user_input}\nAnswer:"

    result = llm(prompt)
    response = result[0]["generated_text"]

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
