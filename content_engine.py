import os
import markdown
from dotenv import load_dotenv

from langchain_community.document_loaders import YoutubeLoader
from langchain_google_genai import ChatGoogleGenerativeAI

# Load .env (works locally, ignored in Hugging Face)
load_dotenv()

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)

# -----------------------------
# Extract transcript
# -----------------------------
def extract_transcript(url):
    loader = YoutubeLoader.from_youtube_url(url)
    docs = loader.load()
    return docs[0].page_content


# -----------------------------
# Summarization (clean format)
# -----------------------------
def summarize(text):
    safe_text = text[:8000]

    prompt = f"""
Convert this transcript into a HIGH-QUALITY Markdown blog article.

STRICT RULES:
- Use ## for sections
- Use ### for sub-sections
- Use bullet points (-)
- Each bullet on new line
- No inline messy formatting
- Keep clean and readable
- Remove filler

Transcript:
{safe_text}
"""
    return llm.invoke(prompt).content


# -----------------------------
# Generate article
# -----------------------------
def generate_article_from_url(url):
    transcript = extract_transcript(url)
    return summarize(transcript)


# -----------------------------
# Generate title
# -----------------------------
def generate_title(article):
    prompt = f"""
Generate ONLY ONE short blog title.

Rules:
- One line only
- No explanation

Article:
{article[:2000]}
"""
    return llm.invoke(prompt).content.strip().split("\n")[0]


# -----------------------------
# Generate web file
# -----------------------------
def generate_web_files(article):

    try:
        title = generate_title(article)
    except:
        title = "YouTube Generated Article"

    word_count = len(article.split())
    reading_time = max(1, word_count // 200)

    html_body = markdown.markdown(article, extensions=["extra"])

    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{title}</title>
</head>
<body style="font-family:Georgia; max-width:750px; margin:auto; padding:20px;">
    <h1>{title}</h1>
    <p style="color:gray;">⏱ {reading_time} min read</p>
    {html_body}
</body>
</html>
"""

    with open("generated_article.html", "w", encoding="utf-8") as f:
        f.write(html_content)