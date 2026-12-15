from openai import OpenAI

client = OpenAI()

def generate_outreach_email(business, city):

    prompt = f"""
Write a friendly outreach email.

Business:
{business}

City:
{city}

Explain that we generated free sample social media posts.

Encourage them to schedule a demo.

Return plain text.
"""

    r = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return r.choices[0].message.content