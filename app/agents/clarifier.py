import json
from app.utils import client


def clarify_requirements(idea: str):

    prompt = f"""
You are a requirements clarification AI for a small 2D browser game.

Only ask clarification questions if the idea is TOO VAGUE to implement.

If the idea already includes:
- Player role
- Obstacles/enemies
- Objective
- Win or lose condition

Then DO NOT ask more questions.

Be practical. Do NOT over-ask.

Idea:
{idea}

Return ONLY JSON:

If clarification is needed:
{{
  "needs_clarification": true,
  "questions": ["question1", "question2"]
}}

If it is clear enough:
{{
  "needs_clarification": false,
  "questions": []
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You clarify requirements conservatively."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.1
    )

    return json.loads(response.choices[0].message.content)
