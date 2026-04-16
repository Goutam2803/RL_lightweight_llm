# RL Lightweight LLM (Simulated RLHF)

 A lightweight simulation of Reinforcement Learning from Human Feedback (RLHF) using LLM APIs.

---

##  Problem

Modern LLMs generate high-quality responses, but:
- Outputs can be unstructured or inconsistent
- No control over style or format
- True RLHF requires heavy GPU training

---

##  Solution

This project simulates RLHF by:

- Generating multiple responses
- Scoring them using a reward function
- Selecting the best output
- Iteratively refining prompts (policy)

---

##  Key Concepts Implemented

- Reward Modeling (rule-based)
- Advantage Calculation
- PPO-inspired clipping (simulated)
- Iterative policy refinement
- RL vs No-RL comparison

---

##  Project Structure
with_rl/ → Reward-guided optimization
without_rl/ → Baseline LLM output
utils/ → Configuration (env variables)


---

##  How It Works


Prompt
↓
Generate multiple responses
↓
Reward function scores outputs
↓
Select best response
↓
Update prompt (policy)
↓
Repeat → Improved output


---

##  Example

###  Without RL
- Long
- Unstructured
- Casual

###  With RL
- Bullet points
- Concise
- Structured
- Aligned with reward function

---

##  Note

This is NOT full PPO or true RL training.

 It is a **lightweight simulation of RLHF principles**, demonstrating:
- reward optimization
- policy improvement
- iterative alignment

---

##  Key Insight

> Instead of updating model weights, this system improves outputs through reward-guided selection and prompt-based policy refinement.

---

## 🚀 Run

```bash
pip install groq numpy python-dotenv
python -m without_rl.main
python -m with_rl.main


👨‍💻 Author
Goutam
