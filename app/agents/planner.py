import json
import re
from app.utils import client


def extract_json(text: str):
    """
    Safely extract JSON object from LLM output.
    Handles markdown fences and extra text.
    """

    if not text or not text.strip():
        raise ValueError("LLM returned empty response")

    text = text.strip()

    # Remove markdown code fences if present
    text = re.sub(r"^```json", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)

    # Extract first JSON object found
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError(f"No valid JSON found in LLM output:\n{text}")

    return json.loads(match.group())


def plan_game(idea: str):

    prompt = f"""
You are a game design planner AI.

Convert the following idea into a structured JSON plan for a small playable 2D browser game.

Idea:
{idea}

Return STRICTLY valid JSON only.
Do not include explanations.
Do not include markdown.
Do not include comments.

Format:
{{
  "title": "",
  "objective": "",
  "controls": [],
  "mechanics": [],
  "win_condition": "",
  "lose_condition": ""
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a strict JSON generator. Return only raw JSON."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        return extract_json(content)
    except Exception as e:
        raise ValueError(f"Planner JSON parsing failed: {e}")
