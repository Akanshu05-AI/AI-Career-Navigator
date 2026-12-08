from src.retriever import load_vector_store
from src.generator import answer_question, generate_roadmap

if __name__ == "__main__":
    store = load_vector_store()
    response = answer_question("What should I study for a data analytics career?", store)
    print("Answer:", response["answer"])
    print("Sources:", response["sources"])
    profile = {
        "background": "Non-technical graduate",
        "skills": "Basic Python",
        "career_goal": "AI and Machine Learning",
        "study_hours": 10,
        "duration": 8,
    }
    roadmap = generate_roadmap(profile, store)
    print("Roadmap:", roadmap["answer"])
    print("Sources:", roadmap["sources"])
