class VivaSession:
    def __init__(self, viva_id: str, syllabus: str):
        self.viva_id = viva_id
        self.syllabus = syllabus
        self.current_difficulty = "medium"

        self.questions = []
        self.answers = []
        self.evaluations = []

        self._current_question = None


 

    @property
    def history(self):
        return [
            {
                "q": q,
                "a": a,
                "evaluation": e
            }
            for q, a, e in zip(
                self.questions,
                self.answers,
                self.evaluations
            )
        ]

    def last_question(self):
        return self._current_question

 

    def add_question(self, question: str):
        self._current_question = question

    def add_turn(self, question, answer, evaluation):
        self.questions.append(question)
        self.answers.append(answer)
        self.evaluations.append(evaluation)

   

    def final_scorecard(self):
        total = len(self.evaluations)

        avg_accuracy = sum(e["accuracy"] for e in self.evaluations) / total
        avg_depth = sum(e["depth"] for e in self.evaluations) / total
        avg_clarity = sum(e["clarity"] for e in self.evaluations) / total
        avg_confidence = sum(e["confidence"] for e in self.evaluations) / total

        overall = round(
            (avg_accuracy * 0.4 +
             avg_depth * 0.3 +
             avg_clarity * 0.2 +
             avg_confidence * 0.1), 2
        )

        return {
            "accuracy": round(avg_accuracy, 2),
            "depth": round(avg_depth, 2),
            "clarity": round(avg_clarity, 2),
            "confidence": round(avg_confidence, 2),
            "overall_score": overall,
            "verdict": "PASS" if overall >= 6 else "NEEDS IMPROVEMENT"
        }
