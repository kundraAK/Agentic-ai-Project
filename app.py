import os
from flask import Flask, render_template, request, url_for
from agents.image_agent import generate_image
from utils.exporter import save_as_markdown, save_as_pdf
from agents.langchain_pipeline import chain as classic_chain
from agents.lang_graph_pipeline import graph as langgraph_graph

# Initialize Flask app
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    
    if request.method == "POST":
        # 1. Get user input from the form
        topic = request.form.get("topic")
        content_type = request.form.get("content_type")
        tone = request.form.get("tone")
        pipeline_choice = request.form.get("pipeline_choice")
        
        # Combine topic, content_type, and tone for a richer prompt for the agents
        combined_topic = f"{topic} (Content Type: {content_type}, Tone: {tone})"

        # Initial state for execution
        initial_state = {
            "topic": combined_topic,
            "tone": tone,
            "content_type": content_type
        }

        try:
            # 2. Execute the selected pipeline
            if pipeline_choice == "classic_chain":
                # LangChain Classic Chain
                final_state = classic_chain.invoke(initial_state)
                
            elif pipeline_choice == "langgraph_graph":
                # LangGraph
                final_state = langgraph_graph.invoke(initial_state)
                
            else:
                raise ValueError("Invalid pipeline choice.")
            
            # Extract final results from the state
            final_content = final_state.get("final_content", "Error: Final content not found in state.")
            keywords = final_state.get("keywords", "N/A")

            # 3. Generate Image (using only the base topic for DALL-E)
            image_url = generate_image(topic)

            # 4. Export Content
            md_path = save_as_markdown(final_content, topic)
            pdf_path = save_as_pdf(final_content, topic)
            
            # 5. Prepare Results for the template
            results = {
                "final_content": final_content,
                "image_url": image_url,
                "keywords": keywords,
                # Use url_for to generate accessible links for downloads
                "md_url": url_for('static', filename=f'exports/{os.path.basename(md_path)}'),
                "pdf_url": url_for('static', filename=f'exports/{os.path.basename(pdf_path)}'),
                "pipeline": pipeline_choice.replace('_', ' ').title()
            }

        except Exception as e:
            print(f"An error occurred during pipeline execution: {e}")
            results = {
                "final_content": f"An error occurred: {e}",
                "image_url": None,
                "keywords": "Error",
                "pipeline": pipeline_choice.replace('_', ' ').title()
            }
            
    # Render the template with results
    return render_template("index.html", results=results)

if __name__ == "__main__":
    # Ensure the static/exports directory exists before starting the app
    os.makedirs(os.path.join("static", "exports"), exist_ok=True)
    app.run(debug=True, port=5000)