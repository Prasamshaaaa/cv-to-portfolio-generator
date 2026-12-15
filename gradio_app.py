from dotenv import load_dotenv
load_dotenv()

import os
os.environ["CREWAI_TRACING_ENABLED"] = "false"
import html
import tempfile
from pathlib import Path

import pdfplumber
import gradio as gr
from docx import Document
from crewai import Agent, Task, Crew, Process, LLM

MODEL = "gemini/gemini-3.5-flash-lite"


def read_cv_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    cv_content = ""
    if ext == ".pdf":
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                cv_content += (page.extract_text(x_tolerance=1) or "") + "\n"
    elif ext == ".docx":
        doc = Document(file_path)
        for para in doc.paragraphs:
            cv_content += para.text + "\n"
    else:
        raise ValueError("Unsupported file format. Please use .pdf or .docx.")
    return cv_content.strip()


def build_crew(api_key):
    llm = LLM(model=MODEL, api_key=api_key)

    analyzer = Agent(
        role="CV Analyzer",
        goal="Analyze the given CV and extract key skills and experiences for portfolio creation.",
        backstory=(
            "You are an expert CV analyzer. You identify key skills, experiences, "
            "accomplishments, and education, and suggest improvements."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )
    generator = Agent(
        role="Portfolio Generator",
        goal="Generate a professional responsive HTML/CSS/JS portfolio webpage from the CV analysis.",
        backstory=(
            "You create visually appealing, responsive portfolio pages with clean "
            "layouts, good color schemes, and easy navigation."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    analysis_task = Task(
        description=(
            "Analyze the provided CV in detail:\n\n{cv}\n\n"
            "Summarize key skills, experiences, accomplishments, and education. "
            "Use ONLY facts that appear in the CV. Never invent emails, links, metrics, "
            "titles, tools, or claims. Copy contact details exactly as written."
        ),
        expected_output="A detailed summary of skills, experiences, accomplishments, and suggestions.",
        agent=analyzer,
    )
    portfolio_task = Task(
        description=(
            "Generate a responsive HTML/CSS portfolio webpage from the CV analysis. "
            "Include a navbar with the person's name and sections for skills, projects, "
            "experience, certifications, and contact. Use a clean layout with a light/dark "
            "theme toggle. Embed CSS/JS in the HTML and optimize for desktop and mobile. "
            "Use ONLY facts from the CV analysis. Never invent emails, links, metrics, "
            "titles, tools, or claims. Copy contact details exactly as written. "
            "If a link or detail is not in the CV, leave it out instead of using a placeholder. "
            "Do not add 'available for hire' type claims. "
            "Return only the complete HTML document, with no explanation."
        ),
        expected_output="A complete responsive HTML document ready for deployment.",
        agent=generator,
    )

    return Crew(
        agents=[analyzer, generator],
        tasks=[analysis_task, portfolio_task],
        process=Process.sequential,
    )


def process_cv(file_path, api_key):
    cv_text = read_cv_file(file_path)
    crew = build_crew(api_key)
    result = crew.kickoff(inputs={"cv": cv_text})
    return str(result).replace("```html", "").replace("```", "").strip()


def upload_file(filepath, user_key):
    if filepath is None:
        return gr.update(), gr.update(), gr.update()

    api_key = (user_key or "").strip() or os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        msg = "<p style='color:red'>Please enter your Gemini API key first, then upload again.</p>"
        return msg, gr.UploadButton(visible=True), gr.DownloadButton(visible=False)

    try:
        html_content = process_cv(filepath, api_key)
    except Exception as e:
        msg = f"<p style='color:red'>Error: {html.escape(str(e))}</p>"
        return msg, gr.UploadButton(visible=True), gr.DownloadButton(visible=False)

    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", delete=False, encoding="utf-8", prefix="portfolio_"
    )
    tmp.write(html_content)
    tmp.close()

    iframe = (
        f'<iframe srcdoc="{html.escape(html_content)}" '
        'style="width:100%; height:1000px; border:none;"></iframe>'
    )
    return iframe, gr.UploadButton(visible=False), gr.DownloadButton(
        label="Download Code", value=tmp.name, visible=True
    )


def reset_buttons():
    return gr.UploadButton(label="Regenerate", visible=True), gr.DownloadButton(visible=False)


with gr.Blocks() as demo:
    gr.Markdown("<center><h1>CV to Portfolio Site Generator</h1></center>")
    gr.Markdown(
        "<center><h3>Upload your CV (PDF or DOCX) to generate a portfolio website.</h3></center>"
    )

    key_box = gr.Textbox(
        label="Your Gemini API key",
        type="password",
        placeholder="Get a free key at aistudio.google.com/apikey. It is only used for your request and is not stored.",
    )
    u = gr.UploadButton("Upload CV (.pdf or .docx)", file_count="single")
    d = gr.DownloadButton("Download Portfolio", visible=False)
    output_preview = gr.HTML(
        value="<div style='width:100%; height:300px; border:1px solid #ccc; text-align:center;'>"
        "Upload a file to preview the generated portfolio</div>"
    )

    u.upload(upload_file, [u, key_box], [output_preview, u, d])
    d.click(reset_buttons, None, [u, d])

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))