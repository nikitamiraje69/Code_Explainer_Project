
from agent import CodeExplainerAgent


# ==========================================
# CREATE AGENT
# ==========================================

agent = CodeExplainerAgent()


# ==========================================
# EXPLAIN CODE TASK
# ==========================================

def explain_code_task(code):

    if not code or not code.strip():

        return {
            "language": "Unknown",
            "statistics": {},
            "summary": "Please enter some code.",
            "steps": []
        }


    result = agent.explain(code)


    return result

