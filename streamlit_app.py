import streamlit as st
from config import client
from classifier import init_classifier
from system1 import init_system1
from system2 import init_system2
from router import route_request
from summarizer import summarize_conversation, init_summarizer
import json

# Page Config
st.set_page_config(page_title="Sys1 vs Sys2 Router", page_icon="🧠", layout="wide")

# Initialize modules (idempotent, safe to call on reruns)
init_classifier(client)
init_summarizer(client)
init_system1(client)
init_system2(client)

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

if "backend_conversation" not in st.session_state:
    st.session_state.backend_conversation = []

if "summary" not in st.session_state:
    st.session_state.summary = {}

if "last_route" not in st.session_state:
    st.session_state.last_route = None

# Sidebar for Debug Info
with st.sidebar:
    st.header("🧠 System Internals")
    
    st.subheader("Last Route Decision")
    if st.session_state.last_route:
        st.info(f"Route: **{st.session_state.last_route}**")
    else:
        st.write("No requests yet.")

    st.subheader("Conversation Summary")
    if st.session_state.summary:
        st.json(st.session_state.summary)
    else:
        st.write("Summary empty (updates every 2 turns).")
    
    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.session_state.backend_conversation = []
        st.session_state.summary = {}
        st.session_state.last_route = None
        st.rerun()

# Main Chat Interface
st.title("System 1 / System 2 Router")
st.caption("A dual-process architecture demo. Simple tasks go to System 1 (fast), complex reasoning goes to System 2 (slow/thoughtful).")

# Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if user_input := st.chat_input("How can I help you?"):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Process Logic
    with st.spinner("Routing and processing..."):
        # Update summary logic (every 2 turns)
        # Check length of existing conversation before adding this new turn
        conv_len = len(st.session_state.backend_conversation)
        if conv_len > 0 and conv_len % 2 == 0:
            with st.status("Updating context summary...", expanded=False):
                st.session_state.summary = summarize_conversation(st.session_state.backend_conversation)
        
        # Route Request
        response = route_request(
            user_message=user_input,
            convo_summary=str(st.session_state.summary)
        )

        # Normalize Output
        if isinstance(response, dict):
            assistant_text = response["final_answer"]
            route_used = "system_2"
        else:
            assistant_text = response.choices[0].message.content
            if assistant_text is None:
                # Handle tool calls or empty content
                if response.choices[0].message.tool_calls:
                    tool_names = [tc.function.name for tc in response.choices[0].message.tool_calls]
                    assistant_text = f"🛠️ Executed tool(s): {', '.join(tool_names)}"
                else:
                    assistant_text = "(No text response)"
            
            route_used = "system_1"

        # Update State
        st.session_state.last_route = route_used
        st.session_state.backend_conversation.append({
            "user": user_input,
            "assistant": assistant_text
        })
        st.session_state.messages.append({"role": "assistant", "content": assistant_text})

    # Display Assistant Response
    with st.chat_message("assistant"):
        st.markdown(assistant_text)
        # Optional: Show badge for which system was used
        if route_used == "system_1":
            st.caption("⚡ Answered by System 1")
        else:
            st.caption("🐢 Answered by System 2")

    # Force rerun to update sidebar immediately
    st.rerun()
