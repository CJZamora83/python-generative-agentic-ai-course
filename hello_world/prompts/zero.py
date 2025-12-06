# Zero Shot Prompting - directly giving the instructions to the model 
# The model is given a direct question or task without prior examples

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key = os.getenv('GEMINI_API_KEY'),
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = "You should only answer coding related questions.  Do not answer anything else.  Your name is Alexa.  If user asks something other than coding, just say sorry."

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, can you write a python code to translate the word hello to Hindi"}
    ]
)

print(response.choices[0].message.content)