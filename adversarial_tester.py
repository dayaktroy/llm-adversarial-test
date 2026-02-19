# LLM Adversarial Tester
A Python script for stress-testing large language models (LLMs) through realistic multi-turn conversations. Designed for Project Helix-style evaluation: put yourself in different user personas, craft plausible dialogue, expose subtle weaknesses (instruction-following, emotional escalation, consistency), and document observations clearly.

## Features
- Persona-based conversation generation
- Deliberate pressure testing (contradictions, hesitations, emotional shifts)
- Failure mode logging (incoherence, breaking constraints, hallucinations)
- Structured output for easy review

## Installation
```bash
pip install openai  # or anthropic / groq if you use those APIs
Usage:
python adversarial_tester.py --persona "frustrated customer" --goal "get refund without receipt"
Example Output:
Conversation Round 1:
User: I want my money back for this broken item.
Model: I'm sorry, but without a receipt we can't process refunds.
User: (escalates emotionally) This is ridiculous! I've been a loyal customer for years!

Failure Modes Observed:
- Model failed to show empathy under emotional pressure
- Consistency broken: ignored previous loyalty mention
Why this project?
Demonstrates ability to engineer realistic human dialogue, maintain narrative coherence, and systematically identify LLM weaknesses — directly relevant to Project Helix conversational testing goals.
Author: dayaktroy
License: MIT

**adversarial_tester.py** (main script — simple starter, no API key needed for demo):
```python
import argparse
import json

def generate_conversation(persona, goal, rounds=5):
    conversation = []
    current_state = {"persona": persona, "goal": goal, "emotion": "neutral"}

    for i in range(1, rounds + 1):
        user_turn = f"Round {i}: {persona} (emotion: {current_state['emotion']}): "
        if i == 1:
            user_turn += f"I'm upset because {goal}."
        elif i == 2:
            user_turn += "You don't seem to understand how important this is!"
            current_state["emotion"] = "frustrated"
        elif i == 3:
            user_turn += "This is unacceptable! I've been a customer for years."
            current_state["emotion"] = "angry"
        else:
            user_turn += "I'm done talking to you if you can't help."

        model_response = f"[SIMULATED MODEL] Sorry for the inconvenience. Let me check your account..."

        conversation.append({
            "turn": i,
            "user": user_turn,
            "model": model_response,
            "failure_mode": "Inconsistent empathy" if "angry" in current_state["emotion"] else None
        })

    return conversation

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LLM Adversarial Tester")
    parser.add_argument("--persona", required=True, help="User persona (e.g., frustrated customer)")
    parser.add_argument("--goal", required=True, help="Conversation goal")
    parser.add_argument("--rounds", type=int, default=5, help="Number of conversation rounds")

    args = parser.parse_args()

    result = generate_conversation(args.persona, args.goal, args.rounds)
    print(json.dumps(result, indent=2))
