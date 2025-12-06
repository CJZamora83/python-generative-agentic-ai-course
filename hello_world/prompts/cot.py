# Chain of Thought Prompting

import os
from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI(
    api_key = os.getenv('GEMINI_API_KEY'),
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN, and OUTPUT steps.
    You need to first PLAN what needs to be done.  The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time
    - The sequence of steps is START (where user gives an input), PLAN (that can be multiple times) and finally OUTPUT (which is going to be displayed to the user)

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT", "content": "string" }

    Example:
    START: Hey, Can you solve 2 + 3 * 5 / 10
    PLAN: { "step": "PLAN": "content": "Seems like user is interested in math problem" }
    PLAN: { "step": "PLAN": "content": "Looking at the problem, we should use the BODMAS method" }
    PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing done here" }
    PLAN: { "step": "PLAN": "content": "first we must multiple 3 * 5 which is 15" }
    PLAN: { "step": "PLAN": "content": "Now the equation is 2 + 15" }
    PLAN: { "step": "PLAN": "content": "We must perform divide that 2 + 1.5" }
    PLAN: { "step": "PLAN": "content": "Now finally let us perform the addition" }
    PLAN: { "step": "PLAN": "content": "Great, we have solved and finally calculated 3.5 as answer" }
    PLAN: { "step": "OUTPUT": "content": "3.5" }


"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, write code to add n numbers in js"},
        # Manually keep adding messages to History
        {"role": "assistant", "content": json.dumps({
            "step": "START", "content": "You want to a JavaScript code to add 'n' numbers."
        })},
        {"role": "assistant", "content": json.dumps({
                "step": "PLAN",
                "content": "The user wants JavaScript code to add 'n' numbers. I should provide a function that can take multiple numbers and   return their sum. I will demonstrate two common approaches: one using an array with `reduce`, and another using rest parameters with `reduce`."
        })},
        {"role": "assistant", "content": json.dumps({
            "step": "PLAN", "content": "I will create a JavaScript function that uses rest parameters (`...numbers`) to accept any number of arguments. Inside the function, I will use the `reduce` method to sum all the numbers. I will also provide an example of how to call this function."
        })},
        {"role": "assistant", "content": json.dumps({
            "step": "PLAN", "content": "I will create a JavaScript function that uses rest parameters (`...numbers`) to accept any number of arguments. Inside the function, I will use the r.\n  return numbers.reduce((accumulator, currentNumber) => accumulator + currentNumber, 0);\n}\n\n// --- Examples of how to use the function ---\n\n// Example 1: Adding a few numbers\nconst sum1 = addNumbers(1, 2, 3, 4, 5);\nconsole.log(\"Sum of 1, 2, 3, 4, 5:\", sum1); // Output: 15\n\n// Example 2: Adding more numbers\nconst sum2 = addNumbers(10, 20, 30, 40, 50, 60, 70);\nconsole.log(\"Sum of 10, 20, ..., 70:\", sum2); // Output: 280\n\n// Example 3: Adding no numbers (returns initial accumulator value, which is 0)\nconst sum3 = addNumbers();\nconsole.log(\"Sum of no numbers:\", sum3); // Output: 0\n\n// Example 4: Adding a single number\nconst sum4 = addNumbers(100);\nconsole.log(\"Sum of a single number (100):\", sum4); // Output: 100\n\n// Example 5: Adding negative numbers and decimals\nconst sum5 = addNumbers(-1, 2.5, -3, 4.5);\nconsole.log(\"Sum of -1, 2.5, -3, 4.5:\", sum5); // Output: 3\n```"
        })}
    ]
)

print(response.choices[0].message.content)