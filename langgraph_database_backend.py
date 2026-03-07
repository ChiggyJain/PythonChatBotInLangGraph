

from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Annotated, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite import SqliteSaver
import operator
import sqlite3
load_dotenv()


# llm model defined
llm = ChatOpenAI()


# graph state defined
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    # take user query from state
    messages = state['messages']
    # send to llm
    response = llm.invoke(messages)
    # response store into state
    return {
        "messages" : [response]
    }


# sqllite db connection
sqlite3DbConnObj = sqlite3.connect(
    # if db is not exist then auto created
    database="chatbot.db",
    # db connection will be used in accross all threads
    check_same_thread=False
)

# creating checkpointer of sqllite
checkpointer = SqliteSaver(conn=sqlite3DbConnObj)

# create the state graph
graph = StateGraph(ChatState)

# add node to your graph
graph.add_node('chat_node', chat_node)
    
# add edge to your graph
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)


# compile the graph
chatbot = graph.compile(checkpointer=checkpointer)


# testing purpose omly

"""
response = chatbot.invoke(
    {
        "messages" : [
            HumanMessage(content="Hi my name is Chirag Jain")
        ]
    },
    config={
        "configurable" : {
            "thread_id" : "1"
        }
    }
)
print(f"Response: {response}")
"""

def retreive_all_threads():
    all_threads = set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(
            checkpoint.config['configurable']['thread_id']
        )
    return list(all_threads)


















