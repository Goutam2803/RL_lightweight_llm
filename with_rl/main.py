from with_rl.llm import generate
from with_rl.reward import reward_fn
from with_rl.advantage import compute_advantages
from with_rl.ppo_sim import select_best

def generate_multiple(prompt, n=5):
    return [generate(prompt) for _ in range(n)]

# base messy prompt
prompt = "Explain Artificial Intelligence in a very casual, messy, opinionated way like talking to a friend"

print("\n--- WITH RL ---\n")

final_output = None

for i in range(3):
    print(f"\n--- Iteration {i+1} ---\n")

    responses = generate_multiple(prompt)
    rewards = [reward_fn(r) for r in responses]
    advantages = compute_advantages(rewards)

    # show all responses + scores
    for j, (res, r) in enumerate(zip(responses, rewards)):
        print(f"\nResponse {j+1} | Reward: {r}")
        print(res[:200], "...")

    best = select_best(responses, advantages)

    print("\n✅ Best in this iteration:\n")
    print(best)

    final_output = best  # take LAST iteration output

    # 🔥 progressive policy updates (IMPORTANT)
    if i == 0:
        prompt += " Rewrite the answer in a slightly structured way using bullet points."
    elif i == 1:
        prompt += " Rewrite strictly using bullet points, no paragraphs, max 5 points, concise and factual."

# 🔥 final output = last iteration
print("\n🔥 FINAL OUTPUT (Iteration 3):\n")
print(final_output)