EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
STORE_DIR = "vector_store"
TOP_K = 4
MIN_SCORE = 0.30  # chunks scoring below this are treated as irrelevant
NOT_FOUND = "I couldn't find this in the university documents."
SAMPLE_QUESTIONS = [
    "What is the minimum attendance required?",
    "Can I pay with JazzCash?",
    "What happens if I miss an exam?",
    "How many library books can I borrow?",
    "What are the hostel rules for visitors?",
]
