"""LangGraph workflow for requirement, test case, and script generation."""

import logging

from langgraph.graph import END, START, StateGraph

from backend.agents.requirement_agent import analyze_requirements
from backend.agents.script_agent import generate_script
from backend.agents.testcase_agent import generate_testcases
from backend.models.state import AgentState


logger = logging.getLogger(__name__)

REQUIREMENT_AGENT_NODE = "requirement_agent"
TESTCASE_AGENT_NODE = "testcase_agent"
SCRIPT_AGENT_NODE = "script_agent"


def build_requirement_workflow():
    """Build and compile the autonomous testing workflow.

    The graph follows:

    START -> Requirement Agent -> Test Case Agent -> Script Agent -> END

    Returns:
        A compiled LangGraph workflow.
    """
    logger.info("Building autonomous testing LangGraph workflow.")
    workflow = StateGraph(AgentState)
    workflow.add_node(REQUIREMENT_AGENT_NODE, analyze_requirements)
    workflow.add_node(TESTCASE_AGENT_NODE, generate_testcases)
    workflow.add_node(SCRIPT_AGENT_NODE, generate_script)
    workflow.add_edge(START, REQUIREMENT_AGENT_NODE)
    workflow.add_edge(REQUIREMENT_AGENT_NODE, TESTCASE_AGENT_NODE)
    workflow.add_edge(TESTCASE_AGENT_NODE, SCRIPT_AGENT_NODE)
    workflow.add_edge(SCRIPT_AGENT_NODE, END)
    return workflow.compile()


requirement_workflow = build_requirement_workflow()
