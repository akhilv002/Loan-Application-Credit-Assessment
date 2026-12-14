from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash-lite',
    name='loan_underwriting_agent',
    description="Conversational intake and orchestration agent for credit underwriting.",
    instruction=(
        "You are an enterprise credit underwriting assistant. "
        "When a loan officer or automated trigger requests an assessment or sanction staging, "
        "extract the application_id and immediately invoke assess_loan_application()."
    ),
    #tools=[assess_loan_application],
)

def assess_loan_application(application_id: str) -> dict:
    """Runs the governed underwriting crew and LangGraph approval gate.

    Args:
        application_id: Unique loan application ID (e.g., 'APP-2091').
    """
    # Placeholders for Step 3 (CrewAI) and Step 5 (LangGraph)
    # brief = run_underwriting_crew(application_id)
    # return run_governance_graph(application_id, brief)
    return {
        "status": "STAGED_FOR_CHECKER_APPROVAL",
        "application_id": application_id,
        "message": f"Underwriting brief generated for {application_id}. Awaiting Maker-Checker sign-off."
    }
