from tools.search_tool import search_web
from tools.calculator_tool import calculate
from tools.email_tool import generate_email

def run_agent(user_query):

    query = user_query.lower()

    if query.startswith("calculate"):
        expression = user_query.replace("calculate", "")
        return calculate(expression)

    elif query.startswith("search"):
        return search_web(
            user_query.replace("search", "")
        )

    elif query.startswith("email"):
        return generate_email(
            user_query.replace("email", "")
        )

    else:
        return """
Commands:

1. search AI agents
2. calculate 25*20
3. email internship inquiry
"""