"""
PROMPT BUILDER
Autopilot Social Media AI

Builds structured prompts for the AI post generator.
"""


def build_prompt(business, city, promotion, tone, platform):

    prompt = f"""
You are an expert social media marketing strategist.

Create a high-converting social media post.

Business:
{business}

City:
{city}

Promotion:
{promotion}

Tone:
{tone}

Platform:
{platform}

Guidelines:

• Write engaging marketing copy
• Mention the location when relevant
• Encourage customer interaction
• Use platform-appropriate style

Return JSON in this format:

{{
  "post": "...",
  "caption": "...",
  "hashtags": ["#tag1", "#tag2"],
  "image_prompt": "...",
  "call_to_action": "..."
}}
"""

    return prompt