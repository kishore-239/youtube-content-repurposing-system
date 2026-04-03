import streamlit as st
from content_engine import generate_article_from_url, generate_web_files

st.title("🎥 YouTube → Article Generator")

url = st.text_input("Enter YouTube URL")

if st.button("Generate"):
    if url:
        with st.spinner("Processing..."):
            article = generate_article_from_url(url)
            generate_web_files(article)

        st.success("Done!")

        with open("generated_article.html", "r", encoding="utf-8") as f:
            html = f.read()

        st.components.v1.html(html, height=600, scrolling=True)
    else:
        st.warning("Enter a valid URL")