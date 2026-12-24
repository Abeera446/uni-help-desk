import json
from pathlib import Path

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config

STORE = Path(__file__).parent / config.STORE_DIR


@st.cache_resource(show_spinner="Loading university documents...")
def load_resources():
    """Runs once per app server, not once per question."""
    index = faiss.read_index(str(STORE / "index.faiss"))
    chunks = json.loads((STORE / "chunks.json").read_text(encoding="utf-8"))
    model = SentenceTransformer(config.EMBEDDING_MODEL)
    return index, chunks, model


def search(question):
    index, chunks, model = load_resources()
    query = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, ids = index.search(query, config.TOP_K)
    return [
        chunks[i]
        for score, i in zip(scores[0], ids[0])
        if i != -1 and score >= config.MIN_SCORE
    ]
