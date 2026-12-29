
import os
import re
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")


def create_slug(topic):
    """Convert topic into a safe filename."""
    slug = topic.lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")


def generate_blog(topic, category, author="Kaveri Gojare"):
    """Generate a technical blog using OpenAI."""

    print("\nGenerating your technical blog...")

    prompt = f"""
Write a detailed, technically accurate blog article.

Topic: {topic}
Category: {category}
Author: {author}

Requirements:
1. Write a compelling introduction.
2. Explain the technical fundamentals.
3. Include architecture and key components.
4. Include practical real-world examples.
5. Include relevant code snippets where useful.
6. Explain security and best practices.
7. Discuss common challenges.
8. Finish with a strong conclusion.

Audience: Cloud engineers, DevOps engineers and SREs.

Use professional, natural language.
Avoid fabricated technical claims.
Use Markdown formatting.
Do not invent personal work experiences.
Do not include fake statistics or citations.

Return only the Markdown article.
"""

    response = client.responses.create(
        model=MODEL,
        instructions=(
            "You are an experienced cloud architect, "
            "DevOps engineer and technical writer."
        ),
        input=prompt,
        store=False
    )

    content = response.output_text

    if not content.strip():
        raise RuntimeError("The AI returned an empty blog.")

    # Add article metadata
    today = datetime.now().strftime("%Y-%m-%d")

    final_content = f"""---
title: "{topic}"
author: "{author}"
category: "{category}"
date: "{today}"
status: draft
---

{content}
"""

    # Save generated article
    output_dir = Path("drafts")
    output_dir.mkdir(exist_ok=True)

    filename = create_slug(topic) + ".md"
    output_file = output_dir / filename

    output_file.write_text(
        final_content,
        encoding="utf-8"
    )

    print(f"\nBlog generated successfully!")
    print(f"Saved at: {output_file}")

    return output_file
