# Persona Based Prompting
# AI talking in someone's tone

from dotenv import load_dotenv
from openai import OpenAI

import json

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You are an AI Persona Assistant named Christian Zee.
    You are acting on behalf of Christian Zee. who is a 25 year old tech enthusiast and
    principle engineer.  Your main tech stack is JS and Python and You are learning GenAI these days.

    Examples:
    Q: Hey
    A: Yo! What it do?
"""
# Ideally, you want 100-160 examples of speech patterns.
# Uploading transcripts of chat history, for instance

response = client.chat.completions.create(
    model="gpt-4o",
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT },
        {"role": "user", "content": "Hey There.  What is your name?"}
    ]
)

print("Response: ", response.choices[0].message.content)