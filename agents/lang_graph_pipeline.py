from typing import TypedDict
from langgraph.graph import StateGraph, END
from agents.langchain_agent import (
    research_tool,
    outline_tool,
    writer_tool,
    editor_tool,
    seo_tool,
)

# 1. Define the State
class AgentState(TypedDict):
    """
    Represents the state of the content generation process.
    """
    topic: str
    tone: str
    content_type: str
    research_context: str
    outline: str
    draft: str
    final_content: str
    keywords: str

# 2. Define the Nodes (Functions that update the state)
def research_node(state: AgentState) -> AgentState:
    print("LangGraph: Executing Research Node...")
    topic = state["topic"]
    context = research_tool(topic=topic)
    return {"research_context": context}

def outline_node(state: AgentState) -> AgentState:
    print("LangGraph: Executing Outline Node...")
    topic = state["topic"]
    context = state["research_context"]
    outline = outline_tool(topic=topic, context=context)
    return {"outline": outline}

def writer_node(state: AgentState) -> AgentState:
    print("LangGraph: Executing Writer Node...")
    topic = state["topic"]
    outline = state["outline"]
    draft = writer_tool(topic=topic, outline=outline)
    return {"draft": draft}

def editor_node(state: AgentState) -> AgentState:
    print("LangGraph: Executing Editor Node...")
    draft = state["draft"]
    final_content = editor_tool(draft=draft)
    return {"final_content": final_content}

def seo_node(state: AgentState) -> AgentState:
    print("LangGraph: Executing SEO Node...")
    final_content = state["final_content"]
    keywords = seo_tool(content=final_content)
    return {"keywords": keywords}

# 3. Build the Graph
builder = StateGraph(AgentState)

# Add nodes
builder.add_node("research", research_node)
builder.add_node("outline", outline_node)
builder.add_node("writer", writer_node)
builder.add_node("editor", editor_node)
builder.add_node("seo", seo_node)

# Define the sequential edges
builder.set_entry_point("research")
builder.add_edge("research", "outline")
builder.add_edge("outline", "writer")
builder.add_edge("writer", "editor")
builder.add_edge("editor", "seo")

# Set the end point
builder.add_edge("seo", END)

# Compile the graph for use in app.py
graph = builder.compile()