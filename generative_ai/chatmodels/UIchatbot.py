
# import streamlit as st
# from dotenv import load_dotenv

# load_dotenv()

# from langchain_huggingface import (
#     ChatHuggingFace,
#     HuggingFacePipeline
# )

# from langchain_core.messages import (
#     AIMessage,
#     SystemMessage,
#     HumanMessage
# )

# # Page configuration
# st.set_page_config(
#     page_title="Funny AI Chatbot",
#     page_icon="🤖",
#     layout="centered"
# )

# # Load model only once
# @st.cache_resource
# def load_chat_model():

#     llm = HuggingFacePipeline.from_model_id(
#         model_id="Qwen/Qwen2.5-0.5B-Instruct",
#         task="text-generation",
#         pipeline_kwargs={
#             "max_new_tokens": 256,
#             "do_sample": False,
#             "return_full_text": False
#         }
#     )

#     return ChatHuggingFace(llm=llm)

# chat_model = load_chat_model()

# # Initialize conversation history
# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         SystemMessage(content="You are a funny AI Agent")
#     ]

# if "chat_ended" not in st.session_state:
#     st.session_state.chat_ended = False

# # UI Header
# st.title("🤖 Funny AI Chatbot")
# st.caption("Chat with your funny AI Agent!")

# # Display conversation
# for message in st.session_state.messages:

#     if isinstance(message, HumanMessage):
#         with st.chat_message("user"):
#             st.write(message.content)

#     elif isinstance(message, AIMessage):
#         with st.chat_message("assistant"):
#             st.write(message.content)

# # Chat input
# if not st.session_state.chat_ended:

#     prompt = st.chat_input("Type your message...")

#     if prompt:

#         if prompt.lower() == "exit":

#             st.session_state.chat_ended = True
#             st.info("Good bye!")

#         else:

#             # Add user message
#             human_message = HumanMessage(content=prompt)
#             st.session_state.messages.append(human_message)

#             with st.chat_message("user"):
#                 st.write(prompt)

#             # Generate AI response
#             with st.chat_message("assistant"):

#                 with st.spinner("AI is thinking..."):

#                     result = chat_model.invoke(
#                         st.session_state.messages
#                     )

#                     st.write(result.content)

#             # Add AI response to history
#             st.session_state.messages.append(
#                 AIMessage(content=result.content)
#             )

# else:
#     st.info("Good bye! Chatbot stopped.")



import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_ollama import ChatOllama

from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Different chatbot modes
MODES = {
    "1. Funny Mode 😂": (
        "You are a funny AI assistant. "
        "Use humor, jokes and playful responses."
    ),

    "2. Sad Mode 😢": (
        "You are a sad and emotional AI assistant. "
        "Respond gently, emotionally and empathetically."
    ),

    "3. Normal Mode 🙂": (
        "You are a helpful AI assistant. "
        "Give clear, simple and informative answers."
    ),

    "4. Agent Mode 🤖": (
        "You are an intelligent AI agent. "
        "Analyze the user's request, break complex tasks "
        "into steps, and provide practical solutions. "
        "Be proactive and explain your reasoning briefly. "
        "Never claim to perform actions you cannot perform."
    )
}

# Load model only once
@st.cache_resource
def load_chat_model():

    return ChatOllama(
        model="mistral",
        temperature=0.7,
        num_predict=128,
        num_ctx=2048
    )


chat_model = load_chat_model()

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "1. Funny Mode 😂"

if "chat_ended" not in st.session_state:
    st.session_state.chat_ended = False

# Header
st.title("🤖 AI Chatbot")
st.caption("Choose your AI personality and start chatting!")

# Mode selection
selected_mode = st.radio(
    "Select Chatbot Mode",
    options=list(MODES.keys()),
    horizontal=False,
    key="mode_selector"
)

# Reset conversation when mode changes
if selected_mode != st.session_state.selected_mode:

    st.session_state.selected_mode = selected_mode

    st.session_state.messages = []

    st.session_state.chat_ended = False

    st.rerun()

# Display current mode
st.info(f"Current Mode: {selected_mode}")

# Display conversation
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)

# Chat input
if not st.session_state.chat_ended:

    prompt = st.chat_input("Type your message...")

    if prompt:

        if prompt.lower().strip() == "exit":

            st.session_state.chat_ended = True
            st.info("Goodbye!")

        else:

            # Add user message
            human_message = HumanMessage(content=prompt)

            st.session_state.messages.append(human_message)

            with st.chat_message("user"):
                st.write(prompt)

            # Create messages with selected system prompt
            conversation = [
                SystemMessage(content=MODES[selected_mode]),
                *st.session_state.messages
            ]

            # Generate AI response
            with st.chat_message("assistant"):

                with st.spinner("AI is thinking..."):

                    result = chat_model.invoke(conversation)

                    st.write(result.content)

            # Save AI response
            st.session_state.messages.append(
                AIMessage(content=result.content)
            )

else:

    st.info("Goodbye! Chatbot stopped.")
