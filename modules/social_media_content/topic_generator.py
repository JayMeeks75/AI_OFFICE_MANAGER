"""
TOPIC GENERATOR
Autopilot Social Media AI
"""

from openai import OpenAI
import json

client = OpenAI()


def generate_topics(business_info, city, num_posts=30):

    prompt = f"""
You are an expert social media strategist.

Business information:
{business_info}

Location:
{city}

Generate {num_posts} social media post topics.

Balance topics across:

- Promotion
- Educational
- Tips
- Engagement
- Behind the scenes
- Testimonials

Return JSON array:

[
  {{
    "day": 1,
    "category": "Tip",
    "topic": "Example topic"
  }}
]
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )

    content = response.choices[0].message.content.strip()

    try:
        return json.loads(content)

    except Exception:

        topics = []

        for line in content.split("\n"):
            line = line.strip()

            if not line:
                continue

            topics.append({
                "topic": line
            })

        return topics