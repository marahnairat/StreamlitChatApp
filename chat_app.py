import streamlit as st
import random

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Local ChatGPT Clone",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Local ChatGPT-Style Chat App")
st.caption("Built with Streamlit • No external APIs or LLMs")

# -----------------------------
# Initialize Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm a mock AI assistant running completely locally. Ask me anything!"
        }
    ]

# -----------------------------
# Display Previous Messages
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Mock Response Generator
# -----------------------------
def generate_mock_response(user_input):
    """
    Simulates AI responses locally without APIs or LLMs.
    """

    user_input = user_input.lower()

    greetings = ["hi", "hello", "hey"]
    # Greetings
    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice([
            "Hello there!",
            "Hi! Nice to meet you.",
            "Hey! How can I help you today?"
        ])

    # About the app
    if "who are you" in user_input or "your name" in user_input:
        return random.choice([
            "I am a mock AI assistant built with Streamlit.",
            "I'm a locally simulated chat assistant.",
            "I respond using Python logic without any external AI."
        ])

    # Python
    if "python" in user_input:
        return random.choice([
            "Python is widely used in web development, AI, and automation.",
            "Python is beginner-friendly and very powerful.",
            "This project itself is built entirely with Python."
        ])

    # Streamlit
    if "streamlit" in user_input:
        return random.choice([
            "Streamlit is a framework for building data apps using Python.",
            "Streamlit makes UI development simple and fast.",
            "This chat interface is created using Streamlit chat components."
        ])

    # Weather
    if "weather" in user_input:
        return random.choice([
            "I cannot access real weather data because I work locally.",
            "Today's weather is simulated because no API is connected.",
            "I can only provide mock responses for weather questions."
        ])

    # Food
    if any(word in user_input for word in ["food", "pizza", "burger"]):
        return random.choice([
            "Pizza is always a good idea.",
            "I think burgers are one of the most popular fast foods.",
            "Food discussions make me hungry too."
        ])

    # Coding
    if any(word in user_input for word in ["code", "coding", "programming"]):
        return random.choice([
            "Programming requires practice and problem solving.",
            "Coding becomes easier with consistent learning.",
            "Python is one of the best languages for beginners."
        ])

    # AI
    if "ai" in user_input or "artificial intelligence" in user_input:
        return random.choice([
            "This app simulates AI behavior locally without real AI integration.",
            "Artificial Intelligence usually relies on trained models.",
            "This project intentionally avoids external AI APIs."
        ])

    # Joke
    if "joke" in user_input:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why did the developer go broke? Because he used up all his cache.",
            "Debugging: removing the needles from the haystack."
        ])

    # Goodbye
    if any(word in user_input for word in ["bye", "goodbye"]):
        return random.choice([
            "Goodbye!",
            "See you later.",
            "Have a great day!"
        ])

    # Default responses
    return random.choice([
        "Interesting question.",
        "Can you tell me more?",
        "This response is generated locally.",
        "No external APIs are being used.",
        "The application is simulating a chatbot using Python logic.",
        "Session state keeps the conversation history visible.",
        "This is a mock assistant response."
    ])


# -----------------------------
# Chat Input
# -----------------------------
user_prompt = st.chat_input("Type your message here...")

if user_prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate local mock response
    assistant_response = generate_mock_response(user_prompt)

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)

    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )