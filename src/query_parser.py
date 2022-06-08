"""
Day 088 - LLM Data Filter
src/query_parser.py

Queries OpenAI to translate English query requests into valid pandas query statements.
"""

import os
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def parse_natural_language_query(query_text: str, columns_list: list) -> str:
    """Translates NL request into a pandas DataFrame query string."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback query statement for testing
        return "age > 30"
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Data Analytics Translator.\n"
        "Convert the user's natural language request into a valid pandas query string expression (for use with df.query()).\n"
        f"Available columns: {json.dumps(columns_list)}\n\n"
        "Rules:\n"
        "1. Write ONLY the query expression itself (e.g. `age > 30 and city in ['NY', 'LA']`).\n"
        "2. Do NOT write full code, import libraries, or wrap it in code fences."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query_text}
            ],
            temperature=0.0
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ OpenAI query parsing failed: {e}")
        return ""
