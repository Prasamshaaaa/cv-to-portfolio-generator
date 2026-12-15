# CV to Portfolio Website Generator

**Live demo:** https://prasamshaaa.github.io/cv-to-portfolio-generator/

Turn your CV (PDF or DOCX) into a responsive, single-file portfolio website. This repo has two versions:

| Version | How it runs | Best for |
|---|---|---|
| **Browser version** (`index.html`) | Entirely in your browser, hosted free on GitHub Pages | Trying it quickly, no install |
| **Python version** (`gradio_app.py`) | Local Gradio app with two CrewAI agents | Running and customizing it yourself |

## Browser version

Open the live demo, choose an AI provider, paste your own API key, upload your CV, and pick a style (Minimal, Dark, Creative, or Corporate). You can preview the result, then download or copy the HTML.

- **No server and no install.** Your CV and key go only to the AI provider you choose.
- **Bring your own key.** Free keys work with Groq and OpenRouter, and Google Gemini is also supported. The key is not saved anywhere.
- **Reads real links.** Link URLs inside a PDF are extracted, so contact links can be accurate.
- **Fact-checked prompts.** The prompt forbids inventing emails, links, metrics, or claims.

Scanned (image-only) PDFs are not supported. Use a text-based PDF or a DOCX.

## Python version

Two CrewAI agents work in sequence: one analyzes the CV, the other generates the site. A Gradio interface handles upload, preview, and download.

### Setup

```bash
git clone https://github.com/Prasamshaaaa/cv-to-portfolio-generator.git
cd cv-to-portfolio-generator
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project folder with your Gemini key (never commit it):

```
GEMINI_API_KEY=your-key-here
```

Run it:

```bash
python gradio_app.py
```

Open http://127.0.0.1:7860, upload your CV, wait a minute or two, then preview and download your portfolio.

## Improvements

- Updated to run on current CrewAI and Gemini versions
- API keys loaded from `.env` instead of hardcoded placeholders
- Removed the unneeded search tool and its extra API key requirement
- Fixed agent configuration issues with newer CrewAI versions
- Fixed Windows file-encoding issues
- Added a browser-only version that needs no server
- Multiple AI providers and four style options in the browser version
- Prompts constrained to prevent invented details

## Tech Stack

CrewAI, Google Gemini, Groq, OpenRouter, Gradio, pdfplumber, python-docx, pdf.js, mammoth.js

## Notes

Output quality depends on the model. Always review the generated site and check names, dates, and links before sharing it.

## License

MIT License, see the [LICENSE](LICENSE) file.
