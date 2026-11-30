
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# --------------------------------
# 1. Load Environment Variables
# --------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# --------------------------------
# 2. Configure Streamlit Page
# --------------------------------

st.set_page_config(
    page_title="My First AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My First AI Assistant")
st.write("Welcome! Ask me anything and let AI help you.")

st.divider()

# --------------------------------
# 3. Check API Key
# --------------------------------

if not API_KEY:
    st.error(
        "Gemini API key not found. "
        "Please add GEMINI_API_KEY to your .env file."
    )
    st.stop()

# --------------------------------
# 4. Initialize Gemini Client
# --------------------------------

try:
    client = genai.Client(api_key=API_KEY)
except Exception as e:
    st.error(f"Unable to initialize Gemini: {e}")
    st.stop()

# --------------------------------
# 5. Initialize Chat History
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------
# 6. Display Previous Messages
# --------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------
# 7. User Input
# --------------------------------

user_prompt = st.chat_input("Type your question here...")

if user_prompt:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate AI Response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=[
                        {
                            "role": "user",
                            "parts": [{"text": user_prompt}]
                        }
                    ]
                )

                ai_response = response.text

                if not ai_response:
                    ai_response = "Sorry, I couldn't generate a response."

                st.markdown(ai_response)

                # Save AI response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": ai_response
                    }
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# --------------------------------
# 8. Clear Chat History
# --------------------------------

st.divider()

if st.button("🗑️ Clear Chat History"):
    st.session_state.messages = []
    st.rerun()

st.caption("Powered by Google Gemini AI and Streamlit")
