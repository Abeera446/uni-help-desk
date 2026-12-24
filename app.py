import streamlit as st

import config
import llm
import rag

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel.")

rag.load_resources()
history = st.session_state.setdefault("history", [])

with st.sidebar:
    st.subheader("Sample questions")
    clicked = None
    for sample in config.SAMPLE_QUESTIONS:
        if st.button(sample, width="stretch"):
            clicked = sample
    st.divider()
    st.caption("Light or dark mode: open the ⋮ menu, then Settings.")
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
