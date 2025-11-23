import os
from fpdf import FPDF

# Define the export directory relative to the static folder
EXPORT_DIR = os.path.join("static", "exports")

def standardize_filename(topic: str, extension: str) -> str:
    """Converts a topic string into a clean, lower-cased filename."""
    # Only use the first part of the topic before the first parenthesis/comma for a clean filename
    clean_topic = topic.split('(')[0].split(',')[0].strip().replace(" ", "_").lower().replace("/", "_").replace("\\", "_")
    if not clean_topic: # Fallback in case of empty string
        clean_topic = "generated_content"
    return f"{clean_topic}.{extension}"

def save_as_markdown(content: str, topic: str) -> str:
    """Saves the content as a Markdown file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = standardize_filename(topic, "md")
    file_path = os.path.join(EXPORT_DIR, filename)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    return file_path

class PDF(FPDF):
    """Custom FPDF class for the project."""
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'AI-Generated Content (Agentic X)', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def save_as_pdf(content: str, topic: str) -> str:
    """Saves the content as a PDF file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filename = standardize_filename(topic, "pdf")
    file_path = os.path.join(EXPORT_DIR, filename)

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", "", 12)
    
    # Simple markdown cleanup for PDF readability
    cleaned_content = content.replace("##", "").replace("#", "").replace("*", "").replace(">", "").strip()

    for line in cleaned_content.split('\n'):
        # Add text, ensure it doesn't break the cell logic
        try:
            pdf.multi_cell(0, 5, line)
            pdf.ln(2)
        except UnicodeEncodeError:
            # Simple handling for characters FPDF might not support
            pdf.multi_cell(0, 5, "Content line skipped due to encoding issue.")
            pdf.ln(2)


    pdf.output(file_path, 'F')
    
    return file_path