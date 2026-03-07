

import streamlit as st
from langgraph_database_backend import chatbot, retreive_all_threads
from langchain.messages import HumanMessage, AIMessage, SystemMessage
import uuid



## ======= utility functions =============\

def generate_thread_id():
    return uuid.uuid4()

def reset_chat():
    st.session_state['thread_id'] = generate_thread_id()
    st.session_state['message_history'] = []
    add_chat_thread(st.session_state['thread_id'])

def add_chat_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
    return chatbot.get_state(
        config={
            "configurable" : {
                "thread_id" : thread_id
            }
        }
    ).values['messages']




#### Session setup ===========

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retreive_all_threads()
add_chat_thread(st.session_state['thread_id'])




##### Sidebar UI =======

st.sidebar.title("Langgraph Chatbot")
if st.sidebar.button("New Chat"):
    reset_chat()
st.sidebar.header("My Conversations")
# st.sidebar.text(st.session_state['thread_id'])
for eachChatThreadId in st.session_state['chat_threads'][::]:
    if st.sidebar.button(str(eachChatThreadId)):
        st.session_state['message_history'] = []
        st.session_state['thread_id'] = eachChatThreadId
        list_messages = load_conversation(eachChatThreadId)
        for message in list_messages:
            role = "assistant"
            if isinstance(message, HumanMessage):
                role = "user"
            st.session_state['message_history'].append({
                "role" : role,
                "content" : message.content
            })



######### Main UI ================


#### loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input("Type here")
if user_input:

    # user messages
    st.session_state['message_history'].append({
        "role" : "user",
        "content" : user_input
    })
    with st.chat_message("user"):
        st.text(user_input)

    # ai messages
    config = {
        "configurable" : {
            "thread_id" : st.session_state['thread_id']
        }
    }

    with st.chat_message("assistant"):

        ai_msg = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {
                    "messages" : [HumanMessage(
                        content=user_input
                    )]
                },
                config={
                    "configurable" : {
                        "thread_id" : st.session_state['thread_id']
                    }
                },
                stream_mode="messages"
            )
        )
        # user messages
        st.session_state['message_history'].append({
            "role" : "assistant",
            "content" : ai_msg
        })  


