import streamlit as st

from config import APP_TITLE, APP_DESCRIPTION, KNOWLEDGE_BASE_DIR, OLLAMA_MODEL
from src.retriever import load_vector_store
from src.generator import generate_roadmap, answer_question

st.set_page_config(page_title=APP_TITLE, page_icon="🧭", layout="wide")


@st.cache_resource
def initialize_vector_store():
    return load_vector_store()


def show_sources(result):
    st.subheader("Retrieved knowledge")
    st.caption("These files were retrieved; individual generated claims are not automatically verified.")
    for name in result["sources"]:
        st.write("- " + name)
    with st.expander("Inspect retrieved passages"):
        for number, doc in enumerate(result["documents"], 1):
            st.markdown(f"**Source {number}: {doc.metadata.get('source', 'Unknown')}**")
            st.text(doc.page_content)


if "roadmap" not in st.session_state:
    st.session_state.roadmap = None
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("🧭 AI Career Navigator")
    page = st.radio("Navigation", [
        "Dashboard", "Roadmap Generator", "Career Assistant", "About Project"
    ])
    st.caption(f"Local AI model: {OLLAMA_MODEL}")
    st.caption("Retrieval: FAISS + MiniLM")

try:
    with st.spinner("Loading knowledge base..."):
        store = initialize_vector_store()
except Exception as error:
    st.error(f"Unable to load the knowledge base: {error}")
    st.info("Run 'python build_index.py' in the project folder, then restart.")
    st.stop()

if page == "Dashboard":
    st.title(APP_TITLE)
    st.write(APP_DESCRIPTION)
    a, b, c = st.columns(3)
    a.metric("Knowledge documents", len(list(KNOWLEDGE_BASE_DIR.glob("*.md"))))
    b.metric("Career pathways", 3)
    c.metric("Indexed chunks", store.index.ntotal)
    st.divider()
    for heading, description in [
        ("AI and Machine Learning", "Python, data preparation, ML and evaluation"),
        ("Data Analytics", "SQL, Python, dashboards and BI"),
        ("Generative AI", "Embeddings, RAG, LLMs and agents"),
    ]:
        st.subheader(heading)
        st.write(description)
    st.info("Choose Roadmap Generator to create a study plan or Career Assistant to ask a question.")

elif page == "Roadmap Generator":
    st.title("Personalised career roadmap")
    with st.form("profile"):
        background = st.selectbox("Educational background", [
            "Non-technical background", "Computer Science / IT",
            "Engineering", "Business / Management", "Other",
        ])
        skills = st.text_area("Current skills", placeholder="Basic Python, Excel")
        career_goal = st.selectbox("Career goal", [
            "AI and Machine Learning", "Data Analytics", "Generative AI",
        ])
        study_hours = st.slider("Study hours per week", 3, 20, 10)
        duration = st.slider("Roadmap duration in weeks", 4, 8, 8)
        submitted = st.form_submit_button("Generate roadmap", type="primary")

    if submitted:
        st.session_state.roadmap = None
        profile = {
            "background": background, "skills": skills.strip() or "Beginner",
            "career_goal": career_goal, "study_hours": study_hours,
            "duration": duration,
        }
        try:
            with st.spinner("Retrieving learning resources and generating roadmap..."):
                st.session_state.roadmap = generate_roadmap(profile, store)
        except Exception as error:
            st.error(f"Generation failed: {error}")
            st.info("Check that Ollama is running and qwen2.5:1.5b is installed.")

    if st.session_state.roadmap:
        result = st.session_state.roadmap
        st.markdown(result["answer"])
        show_sources(result)
        export = (
            "# AI Career Navigator Roadmap\n\n" + result["answer"]
            + "\n\n## Retrieved source files\n"
            + "\n".join("- " + source for source in result["sources"])
        )
        st.download_button("Download roadmap", export, file_name="career_roadmap.md",
                           mime="text/markdown")

elif page == "Career Assistant":
    st.title("AI Career Assistant")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                st.caption("Retrieved: " + ", ".join(message["sources"]))
    question = st.chat_input("Ask about learning AI, analytics, or career preparation...")
    if question and question.strip():
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            try:
                with st.spinner("Retrieving relevant knowledge..."):
                    result = answer_question(question, store)
                st.markdown(result["answer"])
                show_sources(result)
                st.session_state.messages.append({
                    "role": "assistant", "content": result["answer"],
                    "sources": result["sources"],
                })
            except Exception as error:
                st.error(f"Answer generation failed: {error}")

elif page == "About Project":
    st.title("About AI Career Navigator")
    st.write(APP_DESCRIPTION)
    st.subheader("How it works")
    st.code(
        "Markdown knowledge base → text chunks → MiniLM embeddings → FAISS\n"
        "Learner question → semantic retrieval → context + prompt → Qwen/Ollama",
        language="text",
    )
    st.subheader("Limitations")
    st.markdown(
        "- The knowledge base is curated and does not contain live job information.\n"
        "- LLM answers may be inaccurate and require verification.\n"
        "- Retrieved file names do not guarantee claim-level citations.\n"
        "- Chat history is displayed but not passed to the model.\n"
        "- Inference speed depends on available hardware."
    )
    st.subheader("AI tools disclosure")
    st.write("ChatGPT assisted with coding and documentation. Ollama/Qwen supplies local model inference.")
