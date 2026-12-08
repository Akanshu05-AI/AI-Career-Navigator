import time
import streamlit as st

from config import (
    APP_TITLE,
    APP_DESCRIPTION,
    KNOWLEDGE_BASE_DIR,
    OLLAMA_MODEL,
)

from src.retriever import load_vector_store
from src.generator import generate_roadmap, answer_question
from src.ui import apply_custom_css


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_css()


# =========================================================
# SESSION STATE
# =========================================================

DEFAULT_STATE = {
    "navigation": "Dashboard",
    "roadmap": None,
    "messages": [],
    "selected_career": "AI and Machine Learning",
    "roadmap_profile": None,
    "generation_time": None,
    "pending_question": None,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# CAREER CONFIGURATION
# =========================================================

CAREER_OPTIONS = [
    "AI and Machine Learning",
    "Data Analytics",
    "Generative AI",
]

CAREERS = [
    {
        "icon": "🧠",
        "title": "AI & Machine Learning",
        "description": (
            "Build predictive models and intelligent "
            "applications using machine learning."
        ),
        "skills": [
            "Python",
            "Statistics",
            "Pandas",
            "Scikit-learn",
        ],
        "goal": "AI and Machine Learning",
    },
    {
        "icon": "📊",
        "title": "Data Analytics",
        "description": (
            "Transform raw data into meaningful "
            "business insights and visual reports."
        ),
        "skills": [
            "SQL",
            "Excel",
            "Python",
            "Power BI",
        ],
        "goal": "Data Analytics",
    },
    {
        "icon": "✨",
        "title": "Generative AI",
        "description": (
            "Develop intelligent AI assistants using "
            "large language models and RAG."
        ),
        "skills": [
            "LLMs",
            "RAG",
            "LangChain",
            "AI Agents",
        ],
        "goal": "Generative AI",
    },
]


# =========================================================
# NAVIGATION FUNCTIONS
# =========================================================

def navigate_to(page_name):
    st.session_state.navigation = page_name


def select_career(goal):
    st.session_state.selected_career = goal
    st.session_state.career_goal_input = goal
    st.session_state.navigation = "Roadmap Generator"


def set_question(question):
    st.session_state.pending_question = question


def clear_conversation():
    st.session_state.messages = []
    st.session_state.pending_question = None


# =========================================================
# INITIALIZE FAISS VECTOR DATABASE
# =========================================================

@st.cache_resource
def initialize_vector_store():
    return load_vector_store()


# =========================================================
# SOURCE DISPLAY
# =========================================================

def show_sources(result):

    sources = result.get("sources", [])
    documents = result.get("documents", [])

    st.subheader("📚 Retrieved Knowledge Sources")

    st.caption(
        "These documents were retrieved by the system. "
        "Individual generated claims are not automatically verified."
    )

    if not sources:
        st.info("No knowledge sources were returned.")
        return

    for source in sources:
        st.markdown(f"- 📄 `{source}`")

    with st.expander("🔍 Inspect retrieved passages"):

        for number, doc in enumerate(documents, start=1):

            source_name = doc.metadata.get(
                "source", "Unknown"
            )

            st.markdown(
                f"**Source {number}: {source_name}**"
            )

            st.text(doc.page_content)

            st.divider()


# =========================================================
# FOOTER
# =========================================================

def show_footer():

    st.markdown("""
    <div class="app-footer">
        <strong>AI Career Navigator V2.0</strong>
        <br>
        Powered by Ollama • Qwen • FAISS • LangChain • Streamlit
        <br><br>
        Developed by Akanshu Goel
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("🧭 Career Navigator")

    st.caption(
        "Your AI-powered career companion"
    )

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Roadmap Generator",
            "Career Assistant",
            "About Project",
        ],
        key="navigation",
    )

    st.divider()

    st.markdown("### System Information")

    st.info("🟢 Local AI Mode")

    st.caption(f"🤖 Model: {OLLAMA_MODEL}")

    st.caption("🗄️ Vector Database: FAISS")

    st.caption("🧠 Embeddings: MiniLM")

    st.caption("⚡ Framework: LangChain")

    st.divider()

    st.markdown("### Supported Career Paths")

    st.caption("🧠 AI & Machine Learning")
    st.caption("📊 Data Analytics")
    st.caption("✨ Generative AI")

    st.divider()

    st.caption("Version 2.0")

    st.caption("Developed by Akanshu Goel")


# =========================================================
# LOAD KNOWLEDGE BASE
# =========================================================

try:

    with st.spinner("Loading AI knowledge base..."):

        store = initialize_vector_store()

except Exception as error:

    st.error(
        f"Unable to load the knowledge base: {error}"
    )

    st.info(
        "Run 'python build_index.py' in your project "
        "folder and restart the application."
    )

    st.stop()


# =========================================================
# DASHBOARD PAGE
# =========================================================

if page == "Dashboard":

    # Hero banner
    st.markdown("""
    <div class="hero-banner">

        <span style="
            color:#A5B4FC;
            font-size:13px;
            font-weight:600;
            letter-spacing:2px;
        ">
            AI-POWERED CAREER DEVELOPMENT
        </span>

        <h1>Build your future in AI.</h1>

        <p>
            Discover your skill gaps, create personalised
            learning roadmaps, explore practical projects
            and prepare for your next career opportunity.
        </p>

    </div>
    """, unsafe_allow_html=True)

    # Quick action buttons
    c1, c2, c3 = st.columns([1, 1, 2])

    with c1:

        st.button(
            "🚀 Create My Roadmap",
            type="primary",
            use_container_width=True,
            on_click=navigate_to,
            args=("Roadmap Generator",),
        )

    with c2:

        st.button(
            "💬 Ask AI Assistant",
            use_container_width=True,
            on_click=navigate_to,
            args=("Career Assistant",),
        )

    st.write("")

    # Dynamic application metrics
    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "📚 Knowledge Documents",
        len(list(KNOWLEDGE_BASE_DIR.glob("*.md"))),
    )

    m2.metric(
        "🗄️ Indexed Chunks",
        store.index.ntotal,
    )

    m3.metric(
        "🎯 Career Pathways",
        len(CAREERS),
    )

    m4.metric(
        "📅 Learning Duration",
        "4–8 Weeks",
    )

    st.divider()

    # Career pathway cards
    st.subheader("🎯 Explore Career Pathways")

    st.caption(
        "Choose a learning direction aligned with "
        "your interests and career goals."
    )

    columns = st.columns(3)

    for column, career in zip(columns, CAREERS):

        with column:

            tags = "".join(
                f'<span class="tech-tag">{skill}</span>'
                for skill in career["skills"]
            )

            st.markdown(f"""
            <div class="career-card">

                <div style="font-size:38px;">
                    {career["icon"]}
                </div>

                <h3>{career["title"]}</h3>

                <p>{career["description"]}</p>

                <div>{tags}</div>

            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Explore Pathway →",
                key=f"path_{career['goal']}",
                use_container_width=True,
                on_click=select_career,
                args=(career["goal"],),
            )

    st.divider()

    # How it works
    st.subheader("⚙️ How Career Navigator Works")

    steps = [
        (
            "01",
            "👤 Create Profile",
            "Enter your background, skills and career goals.",
        ),
        (
            "02",
            "🔍 Retrieve Knowledge",
            "FAISS retrieves relevant learning resources.",
        ),
        (
            "03",
            "🤖 Generate Roadmap",
            "Local AI generates your personalised study plan.",
        ),
        (
            "04",
            "🚀 Build Portfolio",
            "Complete projects and demonstrate your skills.",
        ),
    ]

    step_columns = st.columns(4)

    for column, (number, title, description) in zip(
        step_columns, steps
    ):

        with column:

            st.markdown(f"### :violet[{number}]")

            st.markdown(f"**{title}**")

            st.caption(description)

    st.divider()

    # Application features
    st.subheader("💡 Why AI Career Navigator?")

    f1, f2, f3 = st.columns(3)

    with f1:

        st.markdown("### 🎯 Personalised Learning")

        st.write(
            "Learning recommendations based on your "
            "background, existing skills and career goals."
        )

    with f2:

        st.markdown("### 📚 Knowledge-Grounded AI")

        st.write(
            "Retrieval-Augmented Generation uses a curated "
            "knowledge base to provide relevant context."
        )

    with f3:

        st.markdown("### 🔒 Local AI Inference")

        st.write(
            "Runs the language model locally through Ollama "
            "without requiring a cloud LLM API key."
        )

    show_footer()


# =========================================================
# ROADMAP GENERATOR PAGE
# =========================================================

elif page == "Roadmap Generator":

    st.title("🚀 Personalised Career Roadmap")

    st.caption(
        "Create a structured learning plan based on your "
        "skills, available time and career goals."
    )

    st.markdown("""
    <div class="hero-banner">
        <h2>Your learning journey starts here.</h2>
        <p>
            Tell us about your background and interests.
            Our RAG-powered assistant will create a
            personalised career development roadmap.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Learner profile form
    with st.form("profile"):

        st.subheader("👤 Learner Profile")

        col1, col2 = st.columns(2)

        with col1:

            background = st.selectbox(
                "Educational background",
                [
                    "Non-technical background",
                    "Computer Science / IT",
                    "Engineering",
                    "Business / Management",
                    "Other",
                ],
            )

        with col2:

            career_goal = st.selectbox(
                "Target career pathway",
                CAREER_OPTIONS,
                index=CAREER_OPTIONS.index(
                    st.session_state.selected_career
                ),
                key="career_goal_input",
            )

        skills = st.text_area(
            "Current skills",
            placeholder=(
                "Example: Basic Python, Excel, "
                "SQL, communication skills..."
            ),
            height=120,
        )

        st.divider()

        st.subheader("📅 Learning Preferences")

        col3, col4 = st.columns(2)

        with col3:

            study_hours = st.slider(
                "Study hours per week",
                min_value=3,
                max_value=20,
                value=10,
            )

        with col4:

            duration = st.slider(
                "Roadmap duration in weeks",
                min_value=4,
                max_value=8,
                value=8,
            )

        submitted = st.form_submit_button(
            "✨ Generate Personalised Roadmap",
            type="primary",
            use_container_width=True,
        )

    # Roadmap generation
    if submitted:

        st.session_state.roadmap = None
        st.session_state.generation_time = None
        st.session_state.selected_career = career_goal

        profile = {
            "background": background,
            "skills": skills.strip() or "Beginner",
            "career_goal": career_goal,
            "study_hours": study_hours,
            "duration": duration,
        }

        st.session_state.roadmap_profile = profile

        try:

            start_time = time.perf_counter()

            with st.spinner(
                "🔍 Retrieving knowledge and generating "
                "your personalised roadmap..."
            ):

                st.session_state.roadmap = generate_roadmap(
                    profile,
                    store,
                )

            st.session_state.generation_time = round(
                time.perf_counter() - start_time,
                2,
            )

            st.success(
                "Your personalised roadmap has been generated!"
            )

        except Exception as error:

            st.error(
                f"Roadmap generation failed: {error}"
            )

            st.info(
                "Ensure Ollama is running and the "
                f"{OLLAMA_MODEL} model is installed."
            )

    # Display generated roadmap
    if st.session_state.roadmap:

        result = st.session_state.roadmap

        saved_profile = st.session_state.roadmap_profile

        st.divider()

        st.subheader("📋 Your Learning Plan Overview")

        r1, r2, r3, r4 = st.columns(4)

        r1.metric(
            "Duration",
            f"{saved_profile['duration']} Weeks",
        )

        r2.metric(
            "Weekly Study",
            f"{saved_profile['study_hours']} Hours",
        )

        r3.metric(
            "Total Study Time",
            (
                saved_profile["duration"]
                * saved_profile["study_hours"]
            ),
        )

        r4.metric(
            "Generation Time",
            f"{st.session_state.generation_time}s",
        )

        st.caption(
            f"Career pathway: {saved_profile['career_goal']}"
        )

        st.divider()

        # Result tabs
        roadmap_tab, sources_tab, export_tab = st.tabs([
            "📖 Learning Roadmap",
            "📚 Knowledge Sources",
            "📥 Download Roadmap",
        ])

        with roadmap_tab:

            st.markdown(result["answer"])

        with sources_tab:

            show_sources(result)

        with export_tab:

            st.subheader("Download Your Learning Plan")

            st.write(
                "Save your personalised roadmap for "
                "future reference and offline learning."
            )

            export = (
                "# AI Career Navigator Roadmap\n\n"
                "## Learner Profile\n\n"
                f"- Background: {saved_profile['background']}\n"
                f"- Current Skills: {saved_profile['skills']}\n"
                f"- Career Goal: {saved_profile['career_goal']}\n"
                f"- Duration: {saved_profile['duration']} weeks\n"
                f"- Weekly Study: {saved_profile['study_hours']} hours\n"
                "\n---\n\n"
                + result["answer"]
                + "\n\n## Retrieved Knowledge Sources\n"
                + "\n".join(
                    f"- {source}"
                    for source in result.get("sources", [])
                )
                + "\n\n---\n"
                + "Generated using AI Career Navigator V2.0"
            )

            st.download_button(
                label="📥 Download Roadmap (.md)",
                data=export,
                file_name="AI_Career_Roadmap.md",
                mime="text/markdown",
                type="primary",
                use_container_width=True,
            )

            st.caption(
                "Review AI-generated recommendations "
                "before following the learning plan."
            )

    show_footer()


# =========================================================
# AI CAREER ASSISTANT PAGE
# =========================================================

elif page == "Career Assistant":

    header_col, clear_col = st.columns([4, 1])

    with header_col:

        st.title("💬 AI Career Assistant")

    with clear_col:

        st.button(
            "🗑️ Clear Chat",
            use_container_width=True,
            on_click=clear_conversation,
        )

    st.caption(
        "Your personal AI mentor for learning, projects "
        "and career development."
    )

    # Welcome banner and suggested questions
    if not st.session_state.messages:

        st.markdown("""
        <div class="hero-banner">

            <h2>👋 How can I help you today?</h2>

            <p>
                Ask me about Artificial Intelligence,
                Machine Learning, Data Analytics,
                Generative AI, practical projects,
                portfolio development or interview preparation.
            </p>

        </div>
        """, unsafe_allow_html=True)

        st.subheader("💡 Suggested Questions")

        suggestions = [
            "How do I start learning Machine Learning?",
            "What skills are required for Data Analytics?",
            "Explain RAG in simple terms.",
            "Suggest two beginner-friendly AI projects.",
            "How can I build a professional GitHub portfolio?",
            "What should I learn to become a Generative AI developer?",
        ]

        suggestion_columns = st.columns(2)

        for index, suggestion in enumerate(suggestions):

            with suggestion_columns[index % 2]:

                st.button(
                    suggestion,
                    key=f"suggestion_{index}",
                    use_container_width=True,
                    on_click=set_question,
                    args=(suggestion,),
                )

    # Display existing conversation
    for index, message in enumerate(
        st.session_state.messages
    ):

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                st.caption(
                    "📚 Retrieved sources: "
                    + ", ".join(message["sources"])
                )

            if message.get("generation_time") is not None:

                st.caption(
                    "⚡ Generated in "
                    f"{message['generation_time']} seconds"
                )

            if message.get("documents"):

                with st.expander(
                    f"Inspect retrieved passages ({index + 1})"
                ):

                    for number, doc in enumerate(
                        message["documents"], start=1
                    ):

                        st.markdown(
                            f"**Source {number}: "
                            f"{doc.metadata.get('source', 'Unknown')}**"
                        )

                        st.text(doc.page_content)

    # Chat input
    typed_question = st.chat_input(
        "Ask anything about your AI career..."
    )

    suggested_question = st.session_state.pop(
        "pending_question",
        None,
    )

    question = typed_question or suggested_question

    # Generate assistant response
    if question and question.strip():

        question = question.strip()

        st.session_state.messages.append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                start_time = time.perf_counter()

                with st.spinner(
                    "🔍 Searching the knowledge base..."
                ):

                    result = answer_question(
                        question,
                        store,
                    )

                elapsed_time = round(
                    time.perf_counter() - start_time,
                    2,
                )

                st.markdown(result["answer"])

                show_sources(result)

                st.caption(
                    f"⚡ Generated in {elapsed_time} seconds"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result.get("sources", []),
                    "documents": result.get("documents", []),
                    "generation_time": elapsed_time,
                })

            except Exception as error:

                st.error(
                    f"Answer generation failed: {error}"
                )

                st.info(
                    "Check that Ollama is running "
                    "and the configured model is available."
                )


# =========================================================
# ABOUT PROJECT PAGE
# =========================================================

elif page == "About Project":

    st.title("ℹ️ About AI Career Navigator")

    st.caption(
        "Retrieval-Augmented Generation based "
        "personalised career guidance system."
    )

    st.markdown("""
    <div class="hero-banner">

        <h2>AI Career Navigator V2.0</h2>

        <p>
            An intelligent educational assistant designed
            to help learners develop technical skills,
            identify learning pathways and build
            industry-relevant project portfolios.
        </p>

    </div>
    """, unsafe_allow_html=True)

    # Problem statement
    st.subheader("🎯 Problem Statement")

    st.write(
        "Learners transitioning into Artificial Intelligence "
        "and Data Analytics often struggle to identify the "
        "right technical skills, learning resources, practical "
        "projects and career pathways."
    )

    # Proposed solution
    st.subheader("💡 Proposed Solution")

    st.write(
        "AI Career Navigator combines semantic search, "
        "a curated knowledge base and a locally hosted "
        "large language model to generate personalised "
        "learning recommendations."
    )

    st.divider()

    # Architecture diagram
    st.subheader("🏗️ System Architecture")

    st.graphviz_chart("""
    digraph RAG {

        rankdir=TB;

        graph [
            bgcolor="transparent",
            pad=0.4,
            nodesep=0.4,
            ranksep=0.5
        ];

        node [
            shape=box,
            style="rounded,filled",
            color="#6366F1",
            fillcolor="#111C2E",
            fontcolor="#F8FAFC",
            fontname="Arial",
            margin=0.2
        ];

        edge [
            color="#818CF8",
            arrowsize=0.8
        ];

        A [label="Curated Knowledge Base"];
        B [label="Document Ingestion"];
        C [label="Text Chunking"];
        D [label="MiniLM Embeddings"];
        E [label="FAISS Vector Database"];

        F [label="Learner Profile / Question"];
        G [label="Query Embedding"];
        H [label="Semantic Retrieval"];
        I [label="Retrieved Context + Prompt"];
        J [label="Ollama / Qwen LLM"];
        K [label="Personalised AI Response"];
        L [label="Streamlit Interface"];

        A -> B;
        B -> C;
        C -> D;
        D -> E;

        F -> G;
        G -> H;
        E -> H;
        H -> I;
        F -> I;
        I -> J;
        J -> K;
        K -> L;
    }
    """)

    st.divider()

    # Technology stack
    st.subheader("🛠️ Technology Stack")

    technologies = [
        ("🐍 Python", "Backend development"),
        ("🎨 Streamlit", "Interactive user interface"),
        ("🔗 LangChain", "RAG orchestration"),
        ("🗄️ FAISS", "Vector similarity search"),
        ("🧠 Sentence Transformers", "Text embeddings"),
        ("🤖 Ollama", "Local model inference"),
        ("✨ Qwen 2.5", "AI response generation"),
        ("🧪 Pytest", "Automated unit testing"),
    ]

    tech_columns = st.columns(4)

    for index, (technology, description) in enumerate(
        technologies
    ):

        with tech_columns[index % 4]:

            with st.container(border=True):

                st.markdown(f"**{technology}**")

                st.caption(description)

    st.divider()

    # Current knowledge base metrics
    st.subheader("📊 Knowledge Base Statistics")

    e1, e2, e3 = st.columns(3)

    e1.metric(
        "Knowledge Documents",
        len(list(KNOWLEDGE_BASE_DIR.glob("*.md"))),
    )

    e2.metric(
        "Indexed Chunks",
        store.index.ntotal,
    )

    e3.metric(
        "Career Pathways",
        len(CAREERS),
    )

    st.divider()

    # Real-world applications
    st.subheader("🌍 Real-World Applications")

    st.markdown("""
    - AI training and educational institutes
    - University career guidance departments
    - Educational technology platforms
    - Corporate employee upskilling
    - Career consulting services
    - Learning and development programmes
    """)

    # Limitations
    st.subheader("⚠️ Current Limitations")

    st.markdown("""
    - The curated knowledge base does not contain live job data.
    - AI-generated answers may contain inaccuracies.
    - Retrieved documents do not guarantee claim-level citations.
    - Recommendations may include topics from adjacent career pathways.
    - Chat history is displayed but not passed to the model.
    - Learning progress is not stored permanently.
    - Response generation speed depends on local hardware.
    - Career recommendations do not guarantee employment.
    """)

    # Future improvements
    st.subheader("🚀 Future Enhancements")

    st.markdown("""
    - Career-specific semantic retrieval
    - Hybrid keyword and vector search
    - Structured skill-gap visualisation
    - Learning progress tracking
    - PDF roadmap export
    - Automated retrieval evaluation
    - Conversation-aware AI responses
    - Multilingual learning support
    """)

    st.divider()

    # AI disclosure
    st.subheader("🤖 AI Tools Disclosure")

    st.write(
        "ChatGPT assisted with project architecture, "
        "knowledge base drafting, code development, "
        "prompt engineering, UI design, testing strategy "
        "and documentation."
    )

    st.write(
        "Ollama and Qwen provide local language model "
        "inference. Sentence Transformers generates "
        "document and query embeddings."
    )

    # Developer information
    st.subheader("👨‍💻 Developer Information")

    st.markdown("""
    **Developer:** Akanshu Goel

    **Project:** AI Career Navigator

    **Category:** Generative AI / RAG Application

    **Assignment:** SMARRTIF AI — AI Consultant & Trainer Intern
    """)

    st.link_button(
        "🔗 View GitHub Repository",
        "https://github.com/Akanshu05-AI/AI-Career-Navigator",
        use_container_width=True,
    )

    show_footer()
