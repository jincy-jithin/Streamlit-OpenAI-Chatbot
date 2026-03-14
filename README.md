
# ChatGPT Style Chatbot with LangChain and Streamlit

This project demonstrates a simple **ChatGPT-style conversational chatbot** built using **LangChain**, **OpenAI**, and **Streamlit**.

The application provides a minimal chat interface where users can ask questions and receive responses from an OpenAI language model. The chatbot maintains conversation history during the browser session so that responses remain contextual.

## Features

* ChatGPT-style interface using Streamlit
* OpenAI LLM integration using LangChain
* Session-based chat history
* Simple and lightweight chatbot architecture
* Easy to run locally for learning LangChain

## Requirements

Install dependencies:

```bash
pip install streamlit langchain langchain-openai
```

You will also need an **OpenAI API key**.

Create one at:

[https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)

## Run the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The app will be available at:

```
http://localhost:8501
```

Enter your **OpenAI API key** in the sidebar to begin chatting.

## Example Questions

* What is artificial intelligence?
* Explain machine learning in simple terms.
* What are the benefits of Python programming?
* Tell me about cloud computing.

## Tech Stack

* LangChain
* OpenAI
* Streamlit
