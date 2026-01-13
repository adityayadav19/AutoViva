from uuid import uuid4

from agents.concept_extractor import extract_concepts
from agents.question_generator import QuestionGenerator
from agents.answer_evaluator import AnswerEvaluator
from agents.session_state import VivaSession
from agents.difficulty_controller import next_difficulty


class VivaManager:
    def __init__(self):
        self.sessions = {}
        self.generator = QuestionGenerator()
        self.evaluator = AnswerEvaluator()

   
    def start_viva(self, syllabus_text: str):
        viva_id = str(uuid4())

        concepts = extract_concepts(syllabus_text)
        session = VivaSession(viva_id, syllabus_text)
        session.concepts = concepts

        first_question = self.generator.generate(
            concepts=concepts,
            history=[],
            difficulty=session.current_difficulty
        )

        session.add_question(first_question)
        self.sessions[viva_id] = session

        return viva_id, first_question

    
    def submit_answer(self, viva_id: str, answer: str):
        session = self.sessions[viva_id]

        last_question = session.last_question()

        evaluation = self.evaluator.evaluate(last_question, answer)

        session.add_turn(
            question=last_question,
            answer=answer,
            evaluation=evaluation
        )

        
        session.current_difficulty = next_difficulty(
            session.current_difficulty,
            evaluation["accuracy"]
        )

        next_question = self.generator.generate(
            concepts=session.concepts,
            history=session.history,
            difficulty=session.current_difficulty
        )

        session.add_question(next_question)

        return {
            "evaluation": evaluation,
            "next_question": next_question
        }

    
    def end_viva(self, viva_id: str):
        session = self.sessions[viva_id]
        return session.final_scorecard()
