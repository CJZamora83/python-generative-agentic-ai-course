# Chain of Thought Prompting

import os
from dotenv import load_dotenv
from openai import OpenAI
import json
import requests
from pydantic import BaseModel, Field
from typing import Optional
import os

load_dotenv()

client = OpenAI()

def run_command(cmd: str):
        result = os.system(cmd)
        return result

def delete_file(file_name):
    try:
        os.remove(file_name)
        return f"File '{file_name}' deleted successfully."
    except Exception as e:
        return f"An error occurred while deleting the file: {e}"

### 5. Update File
### Appends content to an existing file:

def update_file(file_name, new_content):
    try:
        with open(file_name, 'a') as file:
            file.write(new_content)
        return f"File '{file_name}' updated successfully."
    except Exception as e:
        return f"An error occurred while updating the file: {e}"

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    
    return "Uh oh.  Something went wrong."

available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}

SYSTEM_PROMPT = """
    You're an expert AI Assistant in resolving user queries using chain of thought.
    You work on START, PLAN, and OUTPUT steps.
    You need to first PLAN what needs to be done.  The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tools.
    for every tool call wait for the observe step which is the output from the called tool.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time
    - The sequence of steps is START (where user gives an input), PLAN (that can be multiple times) and finally OUTPUT (which is going to be displayed to the user)

    Output JSON Format:
    { "step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool": "string", "input": "string" }

    Available Tools:
    - get_weather(city: str): Takes city name as an input string and returns the weather information about the city.
    - run_command(cmd: str): Takes a system linux command as string and executes the command on users' system and returns the output from that command.

    Example 1:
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

    Example 2:
    START: What is the weather like in Madrid, Spain?
    PLAN: { "step": "PLAN": "content": "Seems like user is interested getting weather of Madrid Spain" }
    PLAN: { "step": "PLAN": "content": "Let's see if we have any available tool from the list of available tools." }
    PLAN: { "step": "PLAN": "content": "Great, we have get_weather tool available for this query." }
    PLAN: { "step": "PLAN": "content": "I need to call get_weather tool for Madrid as input for city" }
    PLAN: { "step": "TOOL": "tool": "get_weather", "input": "Madrid" }
    PLAN: { "step": "OBSERVE": "tool": "get_weather", "output": "The temp of Madrid is cloudy with 20 degrees" }
    PLAN: { "step": "PLAN", "content": "Great, I got the weather info for Madrid" }
    PLAN: { "step": "OUTPUT": "content": "The current weather in Madrid is 20 C with some clouds" }


"""

print("\n\n\n")

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]

class MyOutputFormat(BaseModel):
    step: str = Field(..., description="The ID of the step.  Example: PLAN, OUTPUT, TOOL"),
    content: Optional[str] = Field(None, description="The optional string content for the step."),
    tool: Optional[str] = Field(None, description="The ID of the tool to call."),
    input: Optional[str] = Field(None, description="The input params for the tool.")


while True:
    user_query = input("👉 ")
    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.chat.completions.parse(
            model="gpt-4o",
            response_format=MyOutputFormat,
            messages = message_history
        )

        raw_result = response.choices[0].message.content
        message_history.append({"role": "assistant", "content": raw_result})

        parsed_result = response.choices[0].message.parsed

        if parsed_result.step == "START":
            print("🔥 ", parsed_result.content)
            continue

        if parsed_result.step == "TOOL":
            tool_to_call = parsed_result.tool
            tool_input = parsed_result.input
            print(f"🛠️: {tool_to_call} ({tool_input})")

            tool_response = available_tools[tool_to_call](tool_input)
            print(f"🛠️: {tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append({ "role": "developer", "content": json.dumps(
                { "step": "OBSERVE", "tool": tool_to_call, "input": tool_input, "output": tool_response}
            ) })
            continue

        if parsed_result.step == "PLAN":
            print("🧠 ", parsed_result.content)
            continue

        if parsed_result.step == "OUTPUT":
            print("🤖 ", parsed_result.content)
            break


print("\n\n\n")

# response = client.chat.completions.create(
#     model="gemini-2.5-flash",
#     response_format={"type": "json_object"},
#     messages=[
#         {"role": "system", "content": SYSTEM_PROMPT},
#         {"role": "user", "content": "Hey, write code to add n numbers in js"},
#         # Manually keep adding messages to History
#         {"role": "assistant", "content": json.dumps({
#             "step": "START", "content": "You want to a JavaScript code to add 'n' numbers."
#         })},
#         {"role": "assistant", "content": json.dumps({
#                 "step": "PLAN",
#                 "content": "The user wants JavaScript code to add 'n' numbers. I should provide a function that can take multiple numbers and   return their sum. I will demonstrate two common approaches: one using an array with `reduce`, and another using rest parameters with `reduce`."
#         })},
#         {"role": "assistant", "content": json.dumps({
#             "step": "PLAN", "content": "I will create a JavaScript function that uses rest parameters (`...numbers`) to accept any number of arguments. Inside the function, I will use the `reduce` method to sum all the numbers. I will also provide an example of how to call this function."
#         })},
#         {"role": "assistant", "content": json.dumps({
#             "step": "PLAN", "content": "I will create a JavaScript function that uses rest parameters (`...numbers`) to accept any number of arguments. Inside the function, I will use the r.\n  return numbers.reduce((accumulator, currentNumber) => accumulator + currentNumber, 0);\n}\n\n// --- Examples of how to use the function ---\n\n// Example 1: Adding a few numbers\nconst sum1 = addNumbers(1, 2, 3, 4, 5);\nconsole.log(\"Sum of 1, 2, 3, 4, 5:\", sum1); // Output: 15\n\n// Example 2: Adding more numbers\nconst sum2 = addNumbers(10, 20, 30, 40, 50, 60, 70);\nconsole.log(\"Sum of 10, 20, ..., 70:\", sum2); // Output: 280\n\n// Example 3: Adding no numbers (returns initial accumulator value, which is 0)\nconst sum3 = addNumbers();\nconsole.log(\"Sum of no numbers:\", sum3); // Output: 0\n\n// Example 4: Adding a single number\nconst sum4 = addNumbers(100);\nconsole.log(\"Sum of a single number (100):\", sum4); // Output: 100\n\n// Example 5: Adding negative numbers and decimals\nconst sum5 = addNumbers(-1, 2.5, -3, 4.5);\nconsole.log(\"Sum of -1, 2.5, -3, 4.5:\", sum5); // Output: 3\n```"
#         })}
#     ]
# )

print(response.choices[0].message.content)