# main.py

from content_engine import generate_article_from_url, generate_web_files

def main():
    print("=== YouTube Content Repurposing System ===\n")

    url = input("Enter YouTube Video URL: ").strip()

    print("\nProcessing...\n")

    article = generate_article_from_url(url)

    print("\nArticle Generated!\n")

    generate_web_files(article)

    print("\nFile created:")
    print("- generated_article.html")

if __name__ == "__main__":
    main()