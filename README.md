 # AI Evaluation — Mathematics, Probability & Security Logic

Reproducible notebooks evaluating where AI models go wrong on mathematical, statistical, and security reasoning tasks.

Author: Nokutenda Manyembere (Cyber_zw) — AI Security Researcher & Threat Hunter, Harare, Zimbabwe

## What This Repo Does

AI can produce a mathematically convincing answer that is completely wrong. This repo creates verifiable tasks, reference solutions, and rubrics to catch those failures.

Each notebook contains:
- Task: A realistic problem that challenges AI
- Reference Solution: Verified, reproducible answer with Python
- AI Failure Mode: Where AI typically goes wrong
- Rubric: How to grade AI-generated reasoning objectively

## Notebooks

### 1. PIN_Statistics.py
Question: If Top 20 PINs cover 29% of users, what is the real risk?
- Calculates P(success) with 20 tries = 29%
- Calculates P(success) after blocking Top 20 = 1/9980 = 0.01%
- Risk reduction: 2900x
- AI Failure: AI assumes uniform distribution (1/10000) and misses the skew

### 2. Lockout_Probability.py
Question: Does per-account lockout stop low-and-slow attacks?
- Models per-account vs per-device + 24hr memory
- Calculates devices needed to brute-force 10,000 PINs = 2,000 devices
- Fee Logic: System with no memory charges $0 instead of $5
- AI Failure: AI says "use better prompt" instead of "fix state in CODE"

## Philosophy

If a system forgets, an attacker who remembers will win. Build systems that remember.

AI = Translator, Core = Guard, checker in CODE not prompt.

## Skills Demonstrated

AI Model Evaluation | Probability & Statistics | Python (NumPy) | Reference Solution Creation | Benchmarking | Threat Modelling

## Contact
LinkedIn: Nokutenda (Cyber_zw) Manyembere
YouTube: @Cyber_zw
