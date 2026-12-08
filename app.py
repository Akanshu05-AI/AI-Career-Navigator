
import streamlit as st
from html import escape

from config import (
    APP_TITLE,
    APP_DESCRIPTION,
    KNOWLEDGE_BASE_DIR,
    OLLAMA_MODEL,
)

from src.retriever import load_vector_store
from src.generator import generate_roadmap, answer_question
from src.ui import apply_custom_css

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title=APP_TITLE,
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_css()


# ==========================================================
# APPLICATION CONSTANTS
# ==========================================================

APP_VERSION = "2.0"
DEVELOPER = "Akanshu Goel"

# Replace with your actual project repository URL.
GITHUB_URL = ""

CAREER_PATHS = [
    "AI and Machine Learning",
    "Data Analytics",
    "Generative AI",
]

PAGES = [
    "Dashboard",
    "Roadmap Generator",
    "Career Assistant",
    "About Project",
]


# ==========================================================
# SESSION STATE
# ==========================================================

if "navigation" not in st.session_state:
    st.session_state.navigation = "Dashboard"

if "roadmap" not in st.session_state:
    st.session_state.roadmap = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_career" not in st.session_state:
    st.session_state.selected_career = CAREER_PATHS[0]

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def render_html(content):
    """
    Render custom HTML directly without Markdown parsing.
    Only use this function for trusted application HTML.
    """
    st.html(content)


def navigate_to(page, career=None):
    """Navigate to another application page."""

    st.session_state.navigation = page

    if career is not None:
        st.session_state.selected_career = career


def set_question(question):
    """Store a suggested question for processing."""

    st.session_state.pending_question = question


def clear_chat():
    """Clear the current conversation."""

    st.session_state.messages = []
    st.session_state.pending_question = None


def show_footer():
    """Display the application footer."""

    render_html(f"""
    <div class="app-footer" style="
        text-align: center;
        color: #94A3B8;
        border-top: 1px solid #263449;
        margin-top: 50px;
        padding: 30px 10px;
        font-size: 14px;
        line-height: 1.9;
    ">
        <strong>AI Career Navigator V{APP_VERSION}</strong>
        <br>
        Powered by Ollama &middot; Qwen &middot; FAISS
        &middot; LangChain &middot; Streamlit
        <br><br>
        Developed by {DEVELOPER}
    </div>
    """)


def show_hero(title, description, subtitle=None):
    """Display a reusable hero banner."""

    subtitle_html = ""

    if subtitle:
        subtitle_html = f"""
        <div style="
            color: #A5B4FC;
            font-size: 13px;
            font-weight: 600;
            letter-spacing: 2px;
            margin-bottom: 15px;
        ">
            {escape(subtitle)}
        </div>
        """

    render_html(f"""
    <div class="hero-banner" style="
        background: linear-gradient(
            135deg,
            #201A45,
            #19244C
        );
        border: 1px solid #4338CA;
        border-radius: 24px;
        padding: 40px;
        margin-bottom: 24px;
    ">
        {subtitle_html}

        <h1 style="
            color: #F8FAFC;
            font-size: 36px;
            font-weight: 700;
            margin: 0 0 18px 0;
        ">
            {escape(title)}
        </h1>

        <p style="
            color: #CBD5E1;
            font-size: 17px;
            line-height: 1.8;
            margin: 0;
        ">
            {escape(description)}
        </p>
    </div>
    """)


def show_metric(label, value):
    """Display a styled dashboard metric."""

    render_html(f"""
    <div class="metric-card" style="
        background: #111C2E;
        border: 1px solid #263449;
        border-radius: 18px;
        padding: 24px;
        min-height: 125px;
        box-sizing: border-box;
    ">
        <div style="
            color: #E2E8F0;
            font-size: 14px;
            margin-bottom: 12px;
        ">
            {escape(str(label))}
        </div>

        <div style="
            color: #A5B4FC;
            font-size: 34px;
            font-weight: 700;
        ">
            {escape(str(value))}
        </div>
    </div>
    """)


def show_sources(result):
    """Display retrieved knowledge sources."""

    sources = result.get("sources", [])
    documents = result.get("documents", [])

    st.subheader("Retrieved Knowledge")

    st.caption(
        "These documents were retrieved from the knowledge base. "
        "Individual generated claims are not automatically verified."
    )

    if sources:
        for source in sources:
            st.write(f"- {source}")
    else:
        st.info("No source files were returned.")

    if documents:
        with st.expander("Inspect Retrieved Passages"):
            for number, doc in enumerate(documents, start=1):

                source = doc.metadata.get(
                    "source",
                    "Unknown source",
                )

                st.markdown(
                    f"**Source {number}: {source}**"
                )

                st.text(doc.page_content)

                if number < len(documents):
                    st.divider()


# ==========================================================
# VECTOR DATABASE INITIALIZATION
# ==========================================================

@st.cache_resource(show_spinner=False)
def initialize_vector_store():
    """Load and cache the FAISS vector database."""

    return load_vector_store()


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("Career Navigator")

    st.caption(
        "Your AI-powered career companion"
    )

    st.divider()

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        PAGES,
        key="navigation",
        label_visibility="collapsed",
    )

    st.divider()

    st.subheader("System Information")

    render_html("""
    <div style="
        background: #1E293B;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 18px;
        color: #93C5FD;
        display: flex;
        align-items: center;
        gap: 10px;
    ">
        <span style="
            display: inline-block;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #34D399;
        "></span>

        Local AI Mode
    </div>
    """)

    st.caption(f"Model: {OLLAMA_MODEL}")

    st.caption("Vector Database: FAISS")

    st.caption("Embeddings: MiniLM")

    st.caption("Framework: LangChain")

    st.divider()

    st.subheader("Supported Career Paths")

    st.caption("AI and Machine Learning")

    st.caption("Data Analytics")

    st.caption("Generative AI")

    st.divider()

    st.caption(f"Version {APP_VERSION}")

    st.caption(f"Developed by {DEVELOPER}")


# ==========================================================
# LOAD KNOWLEDGE BASE
# ==========================================================

try:

    with st.spinner("Loading knowledge base..."):

        store = initialize_vector_store()

except Exception as error:

    st.error(
        f"Unable to load the knowledge base: {error}"
    )

    st.info(
        "Run the following command in your project terminal "
        "to rebuild the vector database."
    )

    st.code(
        "python build_index.py",
        language="bash",
    )

    st.stop()


knowledge_count = len(
    list(KNOWLEDGE_BASE_DIR.glob("*.md"))
)

indexed_chunks = store.index.ntotal


# ==========================================================
# PAGE 1: DASHBOARD
# ==========================================================

if page == "Dashboard":

    show_hero(
        title="Build your future in AI.",
        description=(
            "Discover your skill gaps, create personalised "
            "learning roadmaps, explore practical projects "
            "and prepare for your next career opportunity."
        ),
        subtitle="AI-POWERED CAREER DEVELOPMENT",
    )

    button_col1, button_col2, button_col3 = st.columns(3)

    with button_col1:

        st.button(
            "Create My Roadmap",
            type="primary",
            use_container_width=True,
            on_click=navigate_to,
            args=("Roadmap Generator",),
        )

    with button_col2:

        st.button(
            "Ask AI Assistant",
            use_container_width=True,
            on_click=navigate_to,
            args=("Career Assistant",),
        )

    st.write("")

    # Dashboard metrics

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        show_metric(
            "Knowledge Documents",
            knowledge_count,
        )

    with col2:

        show_metric(
            "Indexed Chunks",
            indexed_chunks,
        )

    with col3:

        show_metric(
            "Career Pathways",
            len(CAREER_PATHS),
        )

    with col4:

        show_metric(
            "Learning Duration",
            "4-8 Weeks",
        )

    st.divider()

    # Career pathways

    st.header("Explore Career Pathways")

    st.caption(
        "Choose a career pathway that aligns with "
        "your interests and professional goals."
    )

    careers = [
        {
            "title": "AI and Machine Learning",
            "description": (
                "Learn to build predictive models, "
                "analyse datasets and develop intelligent "
                "machine learning applications."
            ),
            "skills": [
                "Python",
                "Statistics",
                "Pandas",
                "Scikit-learn",
            ],
            "number": "01",
        },
        {
            "title": "Data Analytics",
            "description": (
                "Transform raw data into meaningful "
                "business insights through analysis, "
                "visualisation and reporting."
            ),
            "skills": [
                "SQL",
                "Excel",
                "Python",
                "Power BI",
            ],
            "number": "02",
        },
        {
            "title": "Generative AI",
            "description": (
                "Develop intelligent AI applications "
                "using large language models, RAG "
                "systems and AI agents."
            ),
            "skills": [
                "LLMs",
                "RAG",
                "LangChain",
                "AI Agents",
            ],
            "number": "03",
        },
    ]

    career_columns = st.columns(3)

    for index, career in enumerate(careers):

        with career_columns[index]:

            tags = "".join(
                f"""
                <span style="
                    display: inline-block;
                    background: #252B49;
                    color: #C7D2FE;
                    padding: 5px 10px;
                    margin: 4px 3px 4px 0;
                    border-radius: 6px;
                    font-size: 12px;
                ">
                    {escape(skill)}
                </span>
                """
                for skill in career["skills"]
            )

            render_html(f"""
            <div class="career-card" style="
                background: #111C2E;
                border: 1px solid #263449;
                border-radius: 18px;
                padding: 25px;
                min-height: 300px;
                box-sizing: border-box;
            ">

                <div style="
                    color: #818CF8;
                    font-size: 28px;
                    font-weight: 700;
                    margin-bottom: 12px;
                ">
                    {career["number"]}
                </div>

                <h3 style="
                    color: #F8FAFC;
                    font-size: 22px;
                    margin-bottom: 15px;
                ">
                    {escape(career["title"])}
                </h3>

                <p style="
                    color: #94A3B8;
                    line-height: 1.7;
                    font-size: 15px;
                ">
                    {escape(career["description"])}
                </p>

                <div style="margin-top: 18px;">
                    {tags}
                </div>

            </div>
            """)

            st.button(
                "Explore Pathway",
                key=f"career_{index}",
                use_container_width=True,
                on_click=navigate_to,
                args=(
                    "Roadmap Generator",
                    career["title"],
                ),
            )

    st.divider()

    # Application workflow

    st.header("How Career Navigator Works")

    workflow = [
        (
            "01",
            "Create Profile",
            "Enter your background, skills and career goals.",
        ),
        (
            "02",
            "Retrieve Knowledge",
            "FAISS retrieves relevant learning resources.",
        ),
        (
            "03",
            "Generate Roadmap",
            "Local AI generates your personalised study plan.",
        ),
        (
            "04",
            "Build Portfolio",
            "Complete projects and demonstrate your skills.",
        ),
    ]

    workflow_columns = st.columns(4)

    for column, step in zip(
        workflow_columns,
        workflow,
    ):

        with column:

            number, heading, description = step

            render_html(f"""
            <div style="padding: 15px 0;">

                <div style="
                    color: #A78BFA;
                    font-size: 30px;
                    font-weight: 700;
                    margin-bottom: 18px;
                ">
                    {number}
                </div>

                <h4 style="
                    color: #F8FAFC;
                    font-size: 18px;
                    margin-bottom: 12px;
                ">
                    {escape(heading)}
                </h4>

                <p style="
                    color: #94A3B8;
                    font-size: 15px;
                    line-height: 1.7;
                ">
                    {escape(description)}
                </p>

            </div>
            """)

    st.divider()

    # Key benefits

    st.header("Why AI Career Navigator?")

    benefits = [
        (
            "Personalised Learning",
            "Learning recommendations based on your "
            "background, existing skills and career goals.",
        ),
        (
            "Knowledge-Grounded AI",
            "Retrieval-Augmented Generation uses a curated "
            "knowledge base to provide relevant context.",
        ),
        (
            "Local AI Inference",
            "Runs the language model locally through Ollama "
            "without requiring a cloud LLM API key.",
        ),
    ]

    benefit_columns = st.columns(3)

    for column, benefit in zip(
        benefit_columns,
        benefits,
    ):

        with column:

            with st.container(border=True):

                st.subheader(benefit[0])

                st.write(benefit[1])

    show_footer()


# ==========================================================
# PAGE 2: ROADMAP GENERATOR
# ==========================================================

elif page == "Roadmap Generator":

    st.title("Personalised Career Roadmap")

    st.caption(
        "Create a structured learning plan based on your "
        "skills, available time and career goals."
    )

    show_hero(
        title="Your learning journey starts here.",
        description=(
            "Tell us about your background and interests. "
            "Our RAG-powered assistant will create a "
            "personalised career development roadmap."
        ),
    )

    with st.form(
        "learner_profile",
        clear_on_submit=False,
        border=True,
    ):

        st.header("Learner Profile")

        profile_col1, profile_col2 = st.columns(2)

        with profile_col1:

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

        with profile_col2:

            selected_index = CAREER_PATHS.index(
                st.session_state.selected_career
            )

            career_goal = st.selectbox(
                "Target career pathway",
                CAREER_PATHS,
                index=selected_index,
            )

        skills = st.text_area(
            "Current skills",
            placeholder=(
                "Example: Basic Python, Excel, SQL, "
                "communication skills..."
            ),
            height=120,
        )

        st.divider()

        st.header("Learning Preferences")

        preference_col1, preference_col2 = st.columns(2)

        with preference_col1:

            study_hours = st.slider(
                "Study hours per week",
                min_value=3,
                max_value=20,
                value=10,
            )

        with preference_col2:

            duration = st.slider(
                "Roadmap duration in weeks",
                min_value=4,
                max_value=8,
                value=8,
            )

        submitted = st.form_submit_button(
            "Generate Personalised Roadmap",
            type="primary",
            use_container_width=True,
        )

    # Generate roadmap

    if submitted:

        st.session_state.roadmap = None

        st.session_state.selected_career = career_goal

        profile = {
            "background": background,
            "skills": skills.strip() or "Beginner",
            "career_goal": career_goal,
            "study_hours": study_hours,
            "duration": duration,
        }

        try:

            with st.spinner(
                "Retrieving learning resources and "
                "generating your personalised roadmap..."
            ):

                result = generate_roadmap(
                    profile,
                    store,
                )

                st.session_state.roadmap = {
                    "result": result,
                    "profile": profile,
                }

            st.success(
                "Your personalised roadmap has been generated."
            )

        except Exception as error:

            st.error(
                f"Roadmap generation failed: {error}"
            )

            st.info(
                f"Ensure Ollama is running and the "
                f"{OLLAMA_MODEL} model is installed."
            )

    # Display generated roadmap

    if st.session_state.roadmap:

        roadmap_data = st.session_state.roadmap

        result = roadmap_data["result"]

        profile = roadmap_data["profile"]

        st.divider()

        st.header("Your Personalised Learning Plan")

        summary_col1, summary_col2, summary_col3 = (
            st.columns(3)
        )

        with summary_col1:

            show_metric(
                "Duration",
                f'{profile["duration"]} Weeks',
            )

        with summary_col2:

            show_metric(
                "Weekly Commitment",
                f'{profile["study_hours"]} Hours',
            )

        with summary_col3:

            total_hours = (
                profile["duration"]
                * profile["study_hours"]
            )

            show_metric(
                "Total Learning Hours",
                total_hours,
            )

        st.write("")

        st.caption(
            f'Target Career: {profile["career_goal"]}'
        )

        with st.container(border=True):

            st.markdown(result["answer"])

        st.divider()

        show_sources(result)

        # Export roadmap

        export = (
            "# AI Career Navigator Roadmap\n\n"
            f'Career Goal: {profile["career_goal"]}\n\n'
            f'Background: {profile["background"]}\n\n'
            f'Current Skills: {profile["skills"]}\n\n'
            f'Duration: {profile["duration"]} weeks\n\n'
            f'Weekly Study Hours: {profile["study_hours"]}\n\n'
            "---\n\n"
            + result["answer"]
            + "\n\n## Retrieved Source Files\n\n"
            + "\n".join(
                "- " + str(source)
                for source in result.get("sources", [])
            )
        )

        download_col1, download_col2 = st.columns(2)

        with download_col1:

            st.download_button(
                label="Download Roadmap",
                data=export,
                file_name="career_roadmap.md",
                mime="text/markdown",
                type="primary",
                use_container_width=True,
            )

        with download_col2:

            st.button(
                "Ask Career Assistant",
                use_container_width=True,
                on_click=navigate_to,
                args=("Career Assistant",),
            )

    show_footer()


# ==========================================================
# PAGE 3: CAREER ASSISTANT
# ==========================================================

elif page == "Career Assistant":

    heading_col1, heading_col2 = st.columns([4, 1])

    with heading_col1:

        st.title("AI Career Assistant")

    with heading_col2:

        st.button(
            "Clear Chat",
            use_container_width=True,
            on_click=clear_chat,
        )

    st.caption(
        "Your AI mentor for learning, projects "
        "and career development."
    )

    # Welcome section

    if not st.session_state.messages:

        show_hero(
            title="How can I help you today?",
            description=(
                "Ask me about Artificial Intelligence, "
                "Machine Learning, Data Analytics, "
                "Generative AI, practical projects, "
                "portfolio development or interview preparation."
            ),
        )

        st.header("Suggested Questions")

        suggested_questions = [
            "How do I start learning Machine Learning?",
            "What skills are required for Data Analytics?",
            "Explain RAG in simple terms.",
            "Suggest two beginner-friendly AI projects.",
            "How can I build a professional GitHub portfolio?",
            "What should I learn to become a Generative AI developer?",
        ]

        question_columns = st.columns(2)

        for index, question_text in enumerate(
            suggested_questions
        ):

            with question_columns[index % 2]:

                st.button(
                    question_text,
                    key=f"suggested_question_{index}",
                    use_container_width=True,
                    on_click=set_question,
                    args=(question_text,),
                )

    # Display chat history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                st.caption(
                    "Retrieved sources: "
                    + ", ".join(
                        str(source)
                        for source in message["sources"]
                    )
                )

            if message.get("documents"):

                with st.expander(
                    "Inspect Retrieved Passages"
                ):

                    for number, doc in enumerate(
                        message["documents"],
                        start=1,
                    ):

                        st.markdown(
                            f"**Source {number}: "
                            f"{doc.metadata.get('source', 'Unknown')}**"
                        )

                        st.text(doc.page_content)

    # Chat input

    user_question = st.chat_input(
        "Ask anything about your AI career..."
    )

    pending_question = (
        st.session_state.pending_question
    )

    question = user_question or pending_question

    if question and question.strip():

        question = question.strip()

        st.session_state.pending_question = None

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Retrieving relevant knowledge "
                    "and generating response..."
                ):

                    result = answer_question(
                        question,
                        store,
                    )

                st.markdown(result["answer"])

                show_sources(result)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": result["answer"],
                        "sources": result.get(
                            "sources",
                            [],
                        ),
                        "documents": result.get(
                            "documents",
                            [],
                        ),
                    }
                )

            except Exception as error:

                error_message = (
                    f"Answer generation failed: {error}"
                )

                st.error(error_message)

                st.info(
                    "Check that Ollama is running "
                    "and the configured model is available."
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                    }
                )


# ==========================================================
# PAGE 4: ABOUT PROJECT
# ==========================================================

elif page == "About Project":

    st.title("About AI Career Navigator")

    st.caption(
        "Retrieval-Augmented Generation based "
        "personalised career guidance system."
    )

    show_hero(
        title=f"AI Career Navigator V{APP_VERSION}",
        description=(
            "An intelligent educational assistant designed "
            "to help learners develop technical skills, "
            "identify learning pathways and build "
            "industry-relevant project portfolios."
        ),
    )

    # Problem statement

    st.header("Problem Statement")

    st.write(
        "Learners transitioning into Artificial Intelligence "
        "and Data Analytics often struggle to identify the "
        "right technical skills, learning resources, "
        "practical projects and career pathways."
    )

    st.write(
        "Traditional learning resources are frequently "
        "fragmented and generic, making it difficult for "
        "beginners to develop a structured learning plan "
        "that matches their background and goals."
    )

    # Proposed solution

    st.header("Proposed Solution")

    st.write(
        "AI Career Navigator combines semantic search, "
        "a curated knowledge base and a locally hosted "
        "large language model to generate personalised "
        "learning recommendations."
    )

    st.write(
        "The system retrieves relevant information from "
        "career-specific educational documents and supplies "
        "this context to a language model through "
        "Retrieval-Augmented Generation."
    )

    # Why RAG

    st.header("Why Retrieval-Augmented Generation?")

    st.markdown("""
- Provides relevant educational context to the language model.
- Reduces dependence on the model's pretrained knowledge.
- Allows the knowledge base to be updated without retraining.
- Supports inspection of retrieved source documents.
- Enables domain-specific career recommendations.
- Works with locally hosted language models.
    """)

    st.divider()

    # System architecture

    st.header("System Architecture")

    st.graphviz_chart(
        """
        digraph RAG {

            graph [
                bgcolor="transparent",
                rankdir=TB,
                nodesep=0.5,
                ranksep=0.6,
                pad=0.3
            ];

            node [
                shape=box,
                style="rounded,filled",
                color="#6366F1",
                fillcolor="#111C2E",
                fontcolor="#F8FAFC",
                fontname="Arial",
                fontsize=12,
                margin="0.25,0.18",
                penwidth=1.5
            ];

            edge [
                color="#818CF8",
                fontcolor="#CBD5E1",
                fontname="Arial",
                fontsize=10,
                arrowsize=0.8
            ];

            KB [label="Curated Knowledge Base"];
            Ingestion [label="Document Ingestion"];
            Chunking [label="Text Chunking"];
            Embeddings [label="MiniLM Embeddings"];
            FAISS [label="FAISS Vector Database"];

            User [label="Learner Profile / User Query"];
            Query [label="Query Embedding"];
            Retrieval [label="Semantic Retrieval"];
            Context [label="Retrieved Knowledge"];
            Prompt [label="Prompt Construction"];
            LLM [label="Qwen 2.5 via Ollama"];
            Output [label="Personalised AI Response"];

            KB -> Ingestion;
            Ingestion -> Chunking;
            Chunking -> Embeddings;
            Embeddings -> FAISS;

            User -> Query;
            Query -> Retrieval;

            FAISS -> Retrieval;

            Retrieval -> Context;
            Context -> Prompt;
            User -> Prompt;

            Prompt -> LLM;
            LLM -> Output;
        }
        """,
        use_container_width=True,
    )

    st.divider()

    # Technology stack

    st.header("Technology Stack")

    technologies = [
        (
            "Python",
            "Backend development",
        ),
        (
            "Streamlit",
            "Interactive user interface",
        ),
        (
            "LangChain",
            "RAG orchestration",
        ),
        (
            "FAISS",
            "Vector similarity search",
        ),
        (
            "Sentence Transformers",
            "Text embeddings",
        ),
        (
            "Ollama",
            "Local model inference",
        ),
        (
            "Qwen 2.5",
            "AI response generation",
        ),
        (
            "Pytest",
            "Automated unit testing",
        ),
    ]

    for start in range(
        0,
        len(technologies),
        4,
    ):

        technology_columns = st.columns(4)

        for column, technology in zip(
            technology_columns,
            technologies[start:start + 4],
        ):

            with column:

                with st.container(border=True):

                    st.markdown(
                        f"**{technology[0]}**"
                    )

                    st.caption(
                        technology[1]
                    )

    st.divider()

    # Knowledge base statistics

    st.header("Knowledge Base Statistics")

    stats_col1, stats_col2, stats_col3 = st.columns(3)

    with stats_col1:

        show_metric(
            "Knowledge Documents",
            knowledge_count,
        )

    with stats_col2:

        show_metric(
            "Indexed Chunks",
            indexed_chunks,
        )

    with stats_col3:

        show_metric(
            "Career Pathways",
            len(CAREER_PATHS),
        )

    st.divider()

    # Real-world applications

    st.header("Real-World Applications")

    st.markdown("""
- AI training and educational institutes
- University career guidance departments
- Educational technology platforms
- Corporate employee upskilling
- Career consulting services
- Learning and development programmes
    """)

    # Current limitations

    st.header("Current Limitations")

    st.markdown("""
- The curated knowledge base does not contain live job data.
- AI-generated answers may contain inaccuracies.
- Retrieved documents do not guarantee claim-level citations.
- Recommendations may include topics from adjacent career pathways.
- Chat history is displayed but not passed to the model.
- Learning progress is not stored permanently.
- Response generation speed depends on local hardware.
- Career recommendations do not guarantee employment.
- The small local language model may produce incomplete responses.
    """)

    # Future enhancements

    st.header("Future Enhancements")

    st.markdown("""
- Career-specific semantic retrieval
- Hybrid keyword and vector search
- Structured skill-gap visualisation
- Learning progress tracking
- PDF roadmap export
- Automated retrieval evaluation
- Conversation-aware AI responses
- Multilingual learning support
- Resume analysis and career recommendations
- Learning resource recommendation engine
    """)

    st.divider()

    # AI tools disclosure

    st.header("AI Tools Disclosure")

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

    st.header("Developer Information")

    st.markdown(
        f"**Developer:** {DEVELOPER}"
    )

    st.markdown(
        "**Project:** AI Career Navigator"
    )

    st.markdown(
        "**Category:** Generative AI / RAG Application"
    )

    st.markdown(
        "**Assignment:** SMARRTIF AI - "
        "AI Consultant & Trainer Intern"
    )

    st.markdown(
        f"**Version:** {APP_VERSION}"
    )

    if GITHUB_URL:

        st.link_button(
            "View GitHub Repository",
            GITHUB_URL,
            use_container_width=True,
        )

    else:

        st.caption(
            "GitHub repository link will be available "
            "after the project is published."
        )

    show_footer()
