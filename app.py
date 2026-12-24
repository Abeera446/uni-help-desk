import streamlit as st

import config
import llm
import rag

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel.")

DARK_CSS = """
<style>
.stApp, [data-testid="stHeader"], [data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] { background: #17112A; }
[data-testid="stSidebar"], [data-testid="stChatMessage"],
[data-testid="stChatInput"] div { background-color: #251B42; }
.stApp, .stApp h1, .stApp h3, .stApp p, .stApp li, .stApp label,
.stApp textarea, [data-testid="stHeader"] button { color: #F1ECFF; }
.stApp textarea::placeholder { color: #B9AED6; }
[data-testid="stBaseButton-secondary"] { background: #17112A; border-color: #6D5A9E; }
[data-testid="stChatInput"] button svg { color: #F1ECFF; }
</style>
"""

rag.load_resources()
history = st.session_state.setdefault("history", [])

with st.sidebar:
    if st.toggle("🌙 Dark mode"):
        st.markdown(DARK_CSS, unsafe_allow_html=True)
    st.divider()
    st.subheader("Sample questions")
    clicked = None
    for sample in config.SAMPLE_QUESTIONS:
        if st.button(sample, width="stretch"):
            clicked = sample
    st.divider()
    if st.button("Clear chat", type="tertiary"):
        history.clear()


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"])
        if message.get("sources"):
            st.caption("Source: " + "; ".join(message["sources"]))


for message in history:
    show(message)

question = st.chat_input("Ask a question about university policies") or clicked

if question:
    show({"role": "user", "text": question})
    try:
        with st.spinner("Checking the documents..."):
            text, sources = llm.answer(question, rag.search(question))
    except KeyError:
        st.error("GROQ_API_KEY is missing. Add it to your Streamlit secrets.")
    except Exception as error:
        st.error(f"Couldn't get an answer. Please try again. ({type(error).__name__})")
    else:
        reply = {"role": "assistant", "text": text, "sources": sources}
        history += [{"role": "user", "text": question}, reply]
        show(reply)
