# AI Essay Grader Bot

A **Streamlit-based AI essay grading tool** that provides **world-class feedback** on essays in real-time. This version displays the **AI-generated report directly in the app** and allows **previewing uploaded PDF file** before grading. No PDF or HTML download is included.

---

## Features

- Paste text or upload essays in **TXT, MD, or PDF** formats.
- Display **raw essay preview** for TXT/MD files.
- Display **uploaded PDF preview** using `streamlit-pdf`.
- Generate **AI feedback** including:
  - Overall score (0–100)
  - Scores breakdown (Structure, Grammar, Vocabulary, Creativity, Relevance)
  - Strengths & weaknesses
  - Suggestions for improvement
  - Readability metrics
- Option to select **feedback depth**: Brief or Detailed.
- Fully cross-platform: works on **macOS, Linux, Windows**.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/nilay220303/essay-grader-bot.git
cd essay-grader-bot
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set your **Ollama API Key**:

```bash
export OLLAMA_API_KEY="your_api_key_here"  # macOS/Linux
set OLLAMA_API_KEY="your_api_key_here"     # Windows
```

---

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

1. Select the **input method**: Paste Text / Upload TXT/MD / Upload PDF.
2. If uploading a file, preview it directly in the app (PDFs are rendered with `streamlit-pdf`).
3. Optionally, choose **feedback depth**: Brief or Detailed.
4. Click **“Grade My Essay”** to see the AI-generated feedback **directly in the app window**.

---

## Dependencies

- [Streamlit](https://streamlit.io/) – UI framework
- [Ollama Python SDK](https://ollama.com/docs) – AI model client
- [PyPDF2](https://pypi.org/project/PyPDF2/) – PDF text extraction
- [streamlit-pdf](https://pypi.org/project/streamlit-pdf/) – PDF preview inside Streamlit

---

## Notes

- This is a **preview-only version**: no report downloads.
- Works seamlessly across **macOS, Linux, and Windows**.
- Ensure the Ollama API key is set before running the app.
