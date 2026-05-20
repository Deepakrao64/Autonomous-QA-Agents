"""Streamlit frontend for the Autonomous Agent Driven QE Framework."""

import logging
import sys
from pathlib import Path
from typing import Any

import streamlit as st
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.graph.workflow import requirement_workflow  # noqa: E402
from backend.models.state import AgentState  # noqa: E402
from backend.rag.ingest import ingest_requirement  # noqa: E402


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv(PROJECT_ROOT / ".env")


def build_initial_state(
    *,
    uploaded_pdf: Any | None,
    user_story: str,
    title: str,
    description: str,
) -> AgentState:
    """Create the initial workflow state from Streamlit inputs.

    Args:
        uploaded_pdf: Uploaded PDF file from Streamlit, if provided.
        user_story: User story text entered in the sidebar.
        title: Optional requirement title.
        description: Optional requirement description.

    Returns:
        Initial ``AgentState`` for the LangGraph workflow.

    Raises:
        ValueError: If neither a PDF nor user story text is provided.
    """
    if uploaded_pdf is not None:
        logger.info("Ingesting uploaded PDF: %s", uploaded_pdf.name)
        requirement = ingest_requirement(
            "pdf",
            uploaded_pdf,
            title=title or uploaded_pdf.name,
            description=description,
        )
    elif user_story.strip():
        logger.info("Ingesting user story text.")
        requirement = ingest_requirement(
            "text",
            user_story,
            title=title,
            description=description,
        )
    else:
        raise ValueError("Upload a PDF or enter user story text before generating.")

    return {
        "user_input": requirement["content"],
        "retrieved_context": requirement["description"],
    }


def run_workflow(initial_state: AgentState) -> AgentState:
    """Invoke the LangGraph workflow for the supplied state.

    Args:
        initial_state: Initial workflow state.

    Returns:
        Final workflow state produced by LangGraph.
    """
    logger.info("Invoking LangGraph workflow.")
    result = requirement_workflow.invoke(initial_state)
    logger.info("LangGraph workflow completed.")
    return result


def render_outputs(result: AgentState | None) -> None:
    """Render workflow outputs in tabs.

    Args:
        result: Final workflow state, or ``None`` when generation has not run.
    """
    analysis_tab, testcases_tab, script_tab = st.tabs(
        ["Requirement Analysis", "Generated Test Cases", "Generated Playwright Script"]
    )

    with analysis_tab:
        st.markdown(result.get("requirement_analysis", "") if result else "")

    with testcases_tab:
        st.markdown(result.get("generated_testcases", "") if result else "")

    with script_tab:
        st.code(result.get("generated_script", "") if result else "", language="typescript")


def main() -> None:
    """Render and run the Streamlit application."""
    st.set_page_config(
        page_title="Autonomous Agent Driven QE Framework",
        layout="wide",
    )
    st.title("Autonomous Agent Driven QE Framework")

    with st.sidebar:
        st.header("Inputs")
        uploaded_pdf = st.file_uploader("Upload PDF", type=["pdf"])
        user_story = st.text_area("User story text", height=220)
        title = st.text_input("Title")
        description = st.text_area("Description", height=120)
        generate = st.button("Generate", type="primary", use_container_width=True)

    if "workflow_result" not in st.session_state:
        st.session_state.workflow_result = None

    if generate:
        try:
            with st.spinner("Analyzing requirements and generating automation assets..."):
                initial_state = build_initial_state(
                    uploaded_pdf=uploaded_pdf,
                    user_story=user_story,
                    title=title,
                    description=description,
                )
                st.session_state.workflow_result = run_workflow(initial_state)
            st.success("Generation complete.")
        except Exception as exc:
            logger.exception("Generation failed.")
            st.error(f"Generation failed: {exc}")

    render_outputs(st.session_state.workflow_result)


if __name__ == "__main__":
    main()
