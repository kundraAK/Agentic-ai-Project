from langchain_core.runnables import RunnableLambda
from agents.langchain_agent import (
    research_tool,
    outline_tool,
    writer_tool,
    editor_tool,
    seo_tool,
)

def run_classic_chain(state: dict) -> dict:
    """
    Executes the classic sequential chain by updating the state dictionary.
    Initial state must contain 'topic'.
    """
    topic = state.get("topic", "")
    
    # 1. Research (using combined topic from app.py)
    # LangChain tools (decorated with @tool) should be invoked via .invoke with an input dict
    state["research_context"] = research_tool.invoke({"topic": topic})

    # 2. Outline
    state["outline"] = outline_tool.invoke({"topic": topic, "context": state["research_context"]})

    # 3. Writer
    state["draft"] = writer_tool.invoke({"topic": topic, "outline": state["outline"]})

    # 4. Editor
    state["final_content"] = editor_tool.invoke({"draft": state["draft"]})

    # 5. SEO
    state["keywords"] = seo_tool.invoke({"content": state["final_content"]})
    
    return state

# Assign the RunnableLambda wrapper to 'chain' for use in app.py
chain = RunnableLambda(run_classic_chain)