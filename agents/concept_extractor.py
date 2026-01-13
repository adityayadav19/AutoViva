from agents.groq_agent import GroqAgent

groq_agent = GroqAgent()
import json

def extract_concepts(text: str) -> list:
    prompt = f"""
    Extract 5–8 key technical concepts from the following syllabus or topic.
    Return ONLY a JSON list of strings.

    Text:
    {text}
    """

    response = groq_agent.run(prompt)

    try:
        return json.loads(response)
    except:
        return []
