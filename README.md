# 🎥 YouTube → Article Generator

## Overview

This project converts a YouTube video into a structured, readable article using AI.

Instead of manually watching long videos and taking notes, the system extracts the transcript and transforms it into a clean blog-style article.

---

## What it does

* Takes a YouTube video URL
* Extracts the transcript automatically
* Uses an AI model (Gemini) to summarize and structure the content
* Generates a readable article with headings and sections

---

## Example Workflow

YouTube URL → Transcript → AI Processing → Article Output

---

## Tech Stack

* Python
* Streamlit (for UI)
* LangChain
* Google Gemini API

---

## How to Run Locally

1. Clone the repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your API key in `.env`:

```env
GOOGLE_API_KEY=your_api_key_here
```

4. Run the app:

```bash
streamlit run app.py
```

---

## Demo Video

A short demo of the project is available here:
👉 https://drive.google.com/file/d/1gtqZUoC2XSutOIJOgTGmvKtCGwLAD6TD/view?usp=sharing

---

## Notes

* The project works fully in a local environment
* Some platforms (like Hugging Face) may restrict direct YouTube access
* In such cases, transcript fetching may not work due to network limitations

---

## What I learned

* How to build an end-to-end AI pipeline
* Working with APIs and handling real-world limitations
* Designing a simple user interface with Streamlit

---

## Future Improvements

* Export article as PDF
* Improve formatting and styling
* Add support for multiple languages
* Better error handling for unavailable transcripts

---

## Author
Krishna Kishore K
