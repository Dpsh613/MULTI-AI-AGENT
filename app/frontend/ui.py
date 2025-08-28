import streamlit as st
import requests
import json  # Import json for better payload handling

from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

st.set_page_config(
    page_title="Multi AI Agent",
    layout="centered", # Can also be "wide"
    initial_sidebar_state="auto"
)

# Custom CSS for a modern look (optional, but highly recommended)
st.markdown("""
    <style>
    .reportview-container {
        background: #f0f2f6;
    }
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    h1 {
        color: #1a1a2e;
        text-align: center;
        margin-bottom: 2rem;
    }
    h2 {
        color: #0f3460;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .stButton>button {
        background-color: #0f3460;
        color: white;
        border-radius: 0.5rem;
        padding: 0.75rem 1.5rem;
        font-size: 1rem;
        transition: all 0.2s ease-in-out;
        border: none;
    }
    .stButton>button:hover {
        background-color: #1a1a2e;
        transform: translateY(-2px);
    }
    .stTextArea label, .stSelectbox label, .stCheckbox label {
        font-weight: bold;
        color: #1a1a2e;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
        gap: 1rem;
    }
    .chat-message.user {
        background-color: #e0e7ec; /* Light gray-blue */
        justify-content: flex-end;
    }
    .chat-message.agent {
        background-color: #f0f6fa; /* Lighter gray-blue */
        justify-content: flex-start;
    }
    .chat-message .avatar {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        color: white;
        flex-shrink: 0;
    }
    .chat-message.user .avatar {
        background-color: #4CAF50; /* Green */
    }
    .chat-message.agent .avatar {
        background-color: #0f3460; /* Dark blue */
    }
    .chat-message .content {
        flex-grow: 1;
        white-space: pre-wrap; /* Ensures newlines are respected */
        word-wrap: break-word;
    }
    .sidebar .sidebar-content {
        background-color: #f0f2f6;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 Multi AI Agent (Groq & Tavily)")

# --- Session State for Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

API_URL = "http://127.0.0.1:9999/chat"

# --- Sidebar for Configuration ---
with st.sidebar:
    st.header("Agent Configuration")
    system_prompt = st.text_area(
        "Define your AI Agent's persona or instructions:",
        height=100,
        value="You are a helpful AI assistant. Provide concise and accurate answers."
    )
    selected_model = st.selectbox(
        "Select your AI model:",
        settings.ALLOWED_MODEL_NAMES,
        index=0 # Default to the first model
    )
    allow_web_search = st.checkbox("Allow web search", value=True) # Default to true
    st.markdown("---")
    st.write("Powered by Groq and Tavily")

# --- Main Chat Interface ---

# Display previous messages
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.container():
            st.markdown(f"""
                <div class="chat-message user">
                    <div class="avatar">U</div>
                    <div class="content">{message["content"]}</div>
                </div>
            """, unsafe_allow_html=True)
    elif message["role"] == "agent":
        with st.container():
            st.markdown(f"""
                <div class="chat-message agent">
                    <div class="avatar">A</div>
                    <div class="content">{message["content"]}</div>
                </div>
            """, unsafe_allow_html=True)

# User input at the bottom
user_query = st.chat_input("Ask the agent anything...")

if user_query:
    # Add user query to chat history
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Display user message immediately
    with st.container():
        st.markdown(f"""
            <div class="chat-message user">
                <div class="avatar">U</div>
                <div class="content">{user_query}</div>
            </div>
        """, unsafe_allow_html=True)

    # Prepare payload for backend
    payload = {
        "model_name": selected_model,
        "system_prompt": system_prompt,
        "messages": [user_query], # Only send the latest user message for processing
        "allow_search": allow_web_search
    }

    try:
        logger.info(f"Sending request to backend with payload: {json.dumps(payload)}")
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            agent_response = response.json().get("response", "No response from agent.")
            logger.info("Successfully received response from backend")

            # Add agent response to chat history
            st.session_state.messages.append({"role": "agent", "content": agent_response})

            # Display agent message
            with st.container():
                st.markdown(f"""
                    <div class="chat-message agent">
                        <div class="avatar">A</div>
                        <div class="content">{agent_response}</div>
                    </div>
                """, unsafe_allow_html=True)

        else:
            error_message = f"Backend Error: {response.status_code} - {response.text}"
            logger.error(error_message)
            st.error(error_message)
            # Optionally add error to chat history as agent response
            st.session_state.messages.append({"role": "agent", "content": f"Error: {error_message}"})

    except requests.exceptions.ConnectionError:
        error_message = "Failed to connect to the backend server. Please ensure it's running."
        logger.error(error_message)
        st.error(error_message)
        st.session_state.messages.append({"role": "agent", "content": f"Error: {error_message}"})
    except Exception as e:
        error_message = f"An unexpected error occurred: {str(e)}"
        logger.error(error_message)
        st.error(error_message)
        st.session_state.messages.append({"role": "agent", "content": f"Error: {error_message}"})