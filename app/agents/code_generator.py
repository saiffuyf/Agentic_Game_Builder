import json
from app.utils import client


def generate_files(spec: dict):

    prompt = f"""
You are a professional JavaScript game developer.

Generate a small playable browser game using:

- Vanilla JS
- Canvas API
- index.html
- style.css
- game.js
- Must run locally
- No external libraries

Game specification:
{spec}

Return ONLY valid JSON:

{{
  "index.html": "...",
  "style.css": "...",
  "game.js": "..."
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate browser games."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return json.loads(response.choices[0].message.content)
