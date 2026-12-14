# CV to Portfolio Website Generator

## Overview

An AI-powered app that turns your CV (PDF or DOCX) into a responsive, single-file HTML/CSS/JS portfolio website. Two CrewAI agents work in sequence: one analyzes the CV, the other generates the site. A Gradio interface handles upload, preview, and download.

## Features

- **CV analysis:** extracts skills, experience, education, and achievements
- **Portfolio generation:** produces a complete responsive page with a light/dark theme toggle
- **Live preview and download:** view the result in the browser, then download the HTML
- **Easy deployment:** the output is one static file, ready to host anywhere

## Improvements

- Runs on current CrewAI and Google Gemini versions
- Uses a current Gemini model (`gemini-3.5-flash-lite`)
- API key handling through a `.env` file (loaded with `python-dotenv`)
- Removed the unneeded Serper search tool and its extra API key requirement
- Fixed agent configuration issues with newer CrewAI versions
- Fixed Windows file-encoding issues when saving the generated HTML
- Complete dependency list and Windows-friendly setup instructions

## Tech Stack

CrewAI, Google Gemini, Gradio, pdfplumber, python-docx, python-dotenv

## Getting Started

### Prerequisites
- Python 3.10+
- A free Google Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Installation

```bash
git clone https://github.com/Prasamshaaaa/cv-to-portfolio-generator.git
cd cv-to-portfolio-generator
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

### Configure your API key

Create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your-key-here
```

Never commit this file (it is listed in `.gitignore`).

### Run

```bash
python gradio_app.py
```

Open http://127.0.0.1:7860, upload your CV, wait a minute or two, then preview and download your portfolio.

## Notes

Output quality depends on the model. Lighter models give simpler pages; you can change the model in `gradio_app.py` (the `llm = ...` line).

## License

MIT License, see the [LICENSE](LICENSE) file.

## Acknowledgements

CrewAI and Google Gemini.
