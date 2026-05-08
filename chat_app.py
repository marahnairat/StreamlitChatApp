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
    if any(word in user_input for word in greetings):
        return random.choice([
            "Hello there 👋",
            "Hey! How can I help you today?",
            "Hi! Nice to chat with you."
        ])

    if "your name" in user_input:
        return "I'm a locally simulated chat assistant built with Streamlit."

    if "python" in user_input:
        return "Python is great for building web apps, automation, AI, and much more."

    if "streamlit" in user_input:
        return "Streamlit makes it easy to build interactive web applications using pure Python."

    if "bye" in user_input:
        return "Goodbye 👋 Have a great day!"

    # Default fallback responses
    fallback_responses = [
        "That's interesting!",
        "Can you tell me more?",
        "I'm responding locally without any AI model.",
        "This response is generated using simple Python logic.",
        "Streamlit chat components make this very interactive."
    ]

    return random.choice(fallback_responses)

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


