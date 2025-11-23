import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain.tools import tool

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPEN_AI_API_KEY"))

@tool
def research_tool(topic: str) -> str:
    """Provides detailed, structured information about a specific topic."""
    prompt = (
        f"You are a research agent. Provide a detailed overview of the topic: '{topic}'. "
        "Include current trends, background, and important points to include in a blog or a content. "
        "Make it factual and helpful for content creation."
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=700
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error in research_tool: {e}"

@tool
def outline_tool(topic: str, context: str) -> str:
    """Generates a structured content outline based on the research context."""
    prompt = (
        "You are a content strategist. Based on the following topic and context, "
        f"generate a detailed outline for a blog or a script.\n\n"
        f"**Topic:** {topic}\n\n"
        f"**Context:** {context}\n\n"
        "Your outline should have: Introduction, four to six major sections with headings, "
        "bullet points under each section, and a Conclusion. Make it clean and well-structured."
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=800
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error in outline_tool: {e}"

@tool
def writer_tool(topic: str, outline: str) -> str:
    """Writes a full-length content draft from the outline."""
    prompt = (
        "You are a professional content writer. Based on the topic and outline below, "
        "write a full-length content draft, making the tone engaging and informative. "
        "Ensure smooth transitions and a logical flow.\n\n"
        f"**Topic:** {topic}\n\n"
        f"**Outline:** {outline}"
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2200
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error in writer_tool: {e}"

@tool
def editor_tool(draft: str) -> str:
    """Edits and polishes the content draft for grammar, readability, and tone."""
    prompt = (
        "You are a professional content editor. Take the following draft and improve it by: "
        "1. Fixing grammar and punctuation. "
        "2. Improving readability and tone, making it more engaging and conversational. "
        "3. Keeping the original content structure intact.\n\n"
        f"**Draft to Edit:** {draft}"
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=2200
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error in editor_tool: {e}"

@tool
def seo_tool(content: str) -> str:
    """Analyzes content and extracts top 5-10 SEO keywords or phrases."""
    prompt = (
        "You are an SEO specialist. Analyze the following content and extract the top 5 to 10 "
        "SEO keywords or phrases that could help rank the content. List them clearly and concisely.\n\n"
        f"**Content to Analyze:** {content}"
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=200
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error in seo_tool: {e}"