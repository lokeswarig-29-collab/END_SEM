import ast
import operator
import os
from typing import Any

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langchain_groq import ChatGroq

load_dotenv()

MODEL_NAME = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


@tool
def calculator(expression: str) -> str:
    """Evaluate a basic arithmetic expression. Supports +, -, *, /, //, %, ** and parentheses."""
    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def evaluate(node: Any) -> float:
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            if isinstance(node.op, ast.Pow) and abs(node.right.value) > 8:
                raise ValueError("Exponent is too large.")
            return allowed_operators[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](evaluate(node.operand))
        raise ValueError("Only basic arithmetic is allowed.")

    try:
        tree = ast.parse(expression, mode="eval")
        result = evaluate(tree.body)
        return str(result)
    except Exception as exc:
        return f"Calculation error: {exc}"


def build_agent():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add your Groq API key to the .env file."
        )

    llm = ChatGroq(
        model=MODEL_NAME,
        temperature=0,
        api_key=api_key,
    )
    web_search = TavilySearch(
    max_results=5,
    topic="general"
)
    return create_agent(
        model=llm,
        tools=[web_search, calculator],
        system_prompt=(
            "You are a helpful AI assistant. Answer general questions clearly. "
            "Use the DuckDuckGo search tool when the user asks for current, recent, "
            "or web-based information. Use the calculator tool for arithmetic. "
            "When using search results, summarize them and mention uncertainty "
            "if the results are incomplete. Do not claim to have used a tool if you did not."
        ),
    )


_agent = None


def get_agent():
    global _agent
    if _agent is None:
        _agent = build_agent()
    return _agent


def get_response(user_input: str, chat_history=None) -> str:
    """Send a question to the agent. chat_history is a list of LangChain-style messages."""
    messages = list(chat_history or [])
    messages.append({"role": "user", "content": user_input})
    result = get_agent().invoke({"messages": messages})
    last_message = result["messages"][-1]
    return str(last_message.content)


if __name__ == "__main__":
    print("LangChain AI Agent (type 'exit' to stop)")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        try:
            print("\nAI:", get_response(question))
        except Exception as exc:
            print(f"\nError: {exc}")
