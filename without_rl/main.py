from without_rl.llm import generate

prompt = "Explain Artificial Intelligence in a very casual, unstructured, long paragraph style with opinions"

print("\n--- WITHOUT RL ---\n")

response = generate(prompt)
print(response)