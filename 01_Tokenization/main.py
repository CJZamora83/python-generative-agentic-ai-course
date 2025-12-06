import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4o")

text = "Hey There! My name is Keyser Soze"

tokens = encoder.encode(text)

# [25216, 3274, 0, 3673, 1308, 382, 7926, 599, 2632, 1547] <-- LLM continually predicts next token element
print("Tokens", tokens)

decoded = encoder.decode([25216, 3274, 0, 3673, 1308, 382, 7926, 599, 2632, 1547])

print("Decoded", decoded)