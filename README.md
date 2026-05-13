🤖 Multi-AI Agent Platform (Groq + Tavily + FastAPI + Streamlit)
A production-style multi-LLM AI agent system where users can dynamically select AI models, define system prompts, and optionally allow live web search — all through a clean Streamlit interface powered by a FastAPI backend.

This project demonstrates how to build a real AI agent orchestration layer instead of a simple chatbot.
✨ Features
🔀 Switch between multiple LLM models dynamically
🧠 System prompt (persona) control
🌐 Optional live web search using Tavily
⚡ Blazing fast inference via Groq API
🧩 FastAPI backend for AI orchestration
🎨 Modern Streamlit chat UI
🧵 Backend + Frontend run concurrently via threading
🧱 Clean project architecture with logging & custom exceptions
🏗️ Architecture

Streamlit UI  →  FastAPI Backend  →  AI Agent Core  →  Groq LLM + Tavily Search
UI handles chat & configuration
FastAPI validates requests
AI Agent decides whether to call LLM only or LLM + Web Search
Response returned to UI in real time

⚙️ Tech Stack
Backend: FastAPI
Frontend: Streamlit
LLM Inference: Groq API
Web Search: Tavily API
Environment: Python, dotenv, threading, requests

🧠 Supported Models
Defined inside settings.py:
llama-3.3-70b-versatile
llama-3.1-8b-instant


