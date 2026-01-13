from agents.groq_agent import GroqAgent


class QuestionGenerator:
    def __init__(self):
        self.agent = GroqAgent()

    def generate(self, concepts, history, difficulty):
        asked = [h["q"] for h in history]

        prompt = f"""
You are a professional viva examiner.

Concepts: {concepts}
Current difficulty: {difficulty}

Already asked questions:
{asked}

Rules:
- Ask ONLY ONE question
- Avoid repetition strictly
- Probe conceptual understanding
- Prefer "why / how / trade-off" questions
"""

        return self.agent.run(prompt).strip()
