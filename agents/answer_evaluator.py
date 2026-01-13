import json
from agents.groq_agent import GroqAgent


class AnswerEvaluator:
    def __init__(self):
        self.agent = GroqAgent()

    def evaluate(self, question: str, answer: str) -> dict:
        prompt = f"""
You are a strict university viva examiner.

Question:
{question}

Student Answer:
{answer}

Score from 0 to 10 for:
- accuracy
- depth
- clarity
- confidence

Return ONLY valid JSON:
{{
  "accuracy": number,
  "depth": number,
  "clarity": number,
  "confidence": number,
  "remarks": "short feedback"
}}
"""

        response = self.agent.run(prompt)

        try:
            return json.loads(response)
        except Exception:
            return {
                "accuracy": 0,
                "depth": 0,
                "clarity": 0,
                "confidence": 0,
                "remarks": "Evaluation failed"
            }
