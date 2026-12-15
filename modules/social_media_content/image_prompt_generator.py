"""
IMAGE PROMPT GENERATOR
"""

from openai import OpenAI
import json

client = OpenAI()


def generate_image_prompt(topic, city):

    prompt = f"""
Create a photorealistic marketing image prompt.

Topic: {topic}
City: {city}

Requirements:

- cinematic lighting
- photorealistic
- marketing photography
- social media style

Return JSON:

{{ "image_prompt": "..." }}
"""

    try:

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        content = response.choices[0].message.content.strip()

        data = json.loads(content)

        return data["image_prompt"]

    except Exception:

        return f"Photorealistic marketing image of {topic} in {city}, cinematic lighting"