import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage

st.title("ChatGPT Style Chatbot")

openai_api_key = st.sidebar.text_input("OpenAI API Key", type="password")

# Initialize message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Ask something...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )
    
    # Basic API key validation (safe even if openai_api_key is empty)
    if not openai_api_key.startswith("sk-"):
        st.warning("Please enter your OpenAI API key")
        st.stop()

    llm = ChatOpenAI(
        openai_api_key=openai_api_key,
        model="gpt-4o-mini",
        temperature=0.7
    )

    # Convert session history to LangChain messages
    chat_history = []

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_history.append(HumanMessage(content=msg["content"]))
        else:
            chat_history.append(AIMessage(content=msg["content"]))

    # Get LLM response
    response = llm.invoke(chat_history)

    with st.chat_message("assistant"):
        st.markdown(response.content)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response.content}
    )