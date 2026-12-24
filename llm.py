import re

import streamlit as st
from groq import Groq

import config

SYSTEM_PROMPT = f"""You are a university help desk assistant.
Answer ONLY from the numbered excerpts. Never use outside knowledge or guess.
If the excerpts do not answer the question, reply exactly: {config.NOT_FOUND}
Otherwise answer briefly, then add a final line listing the excerpts you used,
in this form: SOURCES: 1, 3"""


def answer(question, chunks):
    """Return (answer_text, list_of_sources)."""
    if not chunks:
        return config.NOT_FOUND, []

    context = "\n\n".join(f"[{n}] {c['text']}" for n, c in enumerate(chunks, 1))
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
    response = client.chat.completions.create(
        model=config.LLM_MODEL,
        temperature=0,
        reasoning_effort="low",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Excerpts:\n{context}\n\nQuestion: {question}"},
        ],
    )
    reply = (response.choices[0].message.content or "").strip()

    if not reply or "find this in the university documents" in reply:
        return config.NOT_FOUND, []

    text, _, cited = reply.partition("SOURCES:")
    numbers = [int(n) for n in re.findall(r"\d+", cited)]
    used = [chunks[n - 1] for n in numbers if 0 < n <= len(chunks)] or chunks
    sources = dict.fromkeys(f"{c['source']} (page {c['page']})" for c in used)
    return text.strip(), list(sources)
