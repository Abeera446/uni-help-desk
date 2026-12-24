# University Help Desk

*Ask the chatbot a question and get an answer with its source.*

I built this web app as part of the **Generative & Agentic AI Training** course offered by **PakAngels, HEC-NCEAC and PEC**.

➡️ **[Try the live app here]([https://your-app-name.streamlit.app](https://uni-policy-chatbot.streamlit.app/))**

## Purpose

Finding one rule in a pile of policy documents takes time. University Help Desk lets you ask in plain words and points you to the document and page the answer came from.

## What it does

You can ask about:

1. Attendance
2. Fees and payments
3. Examinations
4. The library
5. The hostel

The chatbot answers only from these documents and shows the source under each answer. If it can't find an answer, it says "I couldn't find this in the university documents". You can also click a sample question to get started.

> The policies are fictional and made for this course project. Answers are AI-generated, so check them against the source.

## What it's made of

| Tool | Role |
| --- | --- |
| Python | Programming language |
| Streamlit | Web interface and deployment |
| sentence-transformers (`all-MiniLM-L6-v2`) | Turns text into embeddings |
| FAISS | Finds the chunks closest to the question |
| Groq API | Runs the AI model |
| `openai/gpt-oss-120b` | The model that writes the answer |
| Google Colab and Drive | Used to prepare the documents |

| File | Contents |
| --- | --- |
| `app.py` | The chat interface |
| `rag.py` | Loads and searches the document chunks |
| `llm.py` | Calls the Groq API |
| `config.py` | Settings and sample questions |
| `vector_store/` | The saved index and chunks |
| `requirements.txt` | Python libraries the app needs |
| `.streamlit/config.toml` | Purple light and dark themes |

## How to Run

1. Install [Python](https://www.python.org/downloads/) (3.10 or newer). On Windows, tick **Add Python to PATH** if the installer offers it.
2. On this GitHub page, click the green **Code** button, then **Download ZIP**. Unzip it.
3. Open a terminal in the unzipped folder. On Windows, open the folder, type `cmd` in the address bar and press Enter. On a Mac, open Terminal, type `cd ` (with a space), drag the folder into the window and press Enter.
4. Install what the app needs:

```bash
python -m pip install -r requirements.txt
```

5. In the `.streamlit` folder, create a file named `secrets.toml` containing your own free [Groq API key](https://console.groq.com/keys):

```toml
GROQ_API_KEY = "your-key"
```

6. Start the app:

```bash
python -m streamlit run app.py
```

On a Mac, type `python3` instead of `python`.

7. The app opens in your browser. Ask your first question! 🎓
