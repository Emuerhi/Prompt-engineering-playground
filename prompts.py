# Prompt Engineering Playground
# Before vs After examples

def zero_shot(prompt):
    return f"Zero-shot prompt: {prompt}"

def few_shot(examples, prompt):
    examples_text = "\n".join(examples)
    return f"Examples:\n{examples_text}\n\nNow solve:\n{prompt}"

def chain_of_thought(problem):
    return f"Solve this step by step, show your reasoning:\n{problem}\n\nLet's think step by step:"

# Examples
print("--- BEFORE (Bad Prompt) ---")
print("Write about dogs")

print("\n--- AFTER (Good Prompt) ---")
print(chain_of_thought("A store sells 3 apples for $2. How much for 12 apples?"))

print("\n--- FEW-SHOT EXAMPLE ---")
print(few_shot(
    ["Q: 2+2 = 4", "Q: 3+3 = 6"],
    "Q: 4+4 = ?"
))
