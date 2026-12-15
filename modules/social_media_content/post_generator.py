"""
POST GENERATOR
Safe version
"""

from openai import OpenAI
import json

from platform_templates import get_template

client = OpenAI()


def generate_post(topic, city, platform):

    template = get_template(platform)

    prompt = f"""
You are a professional social media marketing expert.

Create a social media post.

Topic: {topic}
City: {city}
Platform: {platform}
Style: {template['style']}

Respond ONLY with JSON:

{{
 "post": "...",
 "caption": "...",
 "hashtags": ["#tag1","#tag2","#tag3"],
 "image_prompt": "...",
 "call_to_action": "..."
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    content = response.choices[0].message.content.strip()

    try:
        return json.loads(content)

    except Exception:

        return {
            "post": content,
            "caption": "",
            "hashtags": [],
            "image_prompt": topic,
            "call_to_action": ""
        }