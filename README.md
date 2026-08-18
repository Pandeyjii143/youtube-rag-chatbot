# 🎥 YouTube RAG Chatbot

An AI-powered **YouTube RAG (Retrieval-Augmented Generation) Chatbot** that allows users to enter a YouTube video URL and ask questions about the video's content.

The application extracts the video's transcript, splits it into meaningful chunks, generates vector embeddings, stores them in FAISS, retrieves the most relevant information, and uses an OpenAI LLM to generate answers.

Built with **Python, LangChain, OpenAI, FAISS, YouTube Transcript API, and Streamlit**.

---

## 🚀 Features

- 🎥 Enter any supported YouTube video URL
- 📝 Automatically extract the video transcript
- 🌐 Support for available transcript languages
- ✂️ Recursive text chunking
- 🧠 OpenAI embeddings
- 🔎 Semantic similarity search using FAISS
- 🤖 Question answering using OpenAI LLM
- 💬 Interactive Streamlit chat interface
- 🗂️ Chat history using Streamlit session state
- ⚡ Real-time processing and responses
- 🔐 API key management using environment variables

---

## 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │   YouTube Video     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Extract Video ID    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ YouTube Transcript  │
                    │       API           │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Text Splitting     │
                    │ RecursiveCharacter  │
                    │    Text Splitter    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ OpenAI Embeddings   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    FAISS Vector     │
                    │       Store         │
                    └──────────┬──────────┘
                               │
                         User Question
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Retriever       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Relevant Transcript │
                    │       Chunks        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   OpenAI LLM        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Final Answer      │
                    └─────────────────────┘
