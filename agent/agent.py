import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from .tools import analyze_review, get_product_info

# Load environment variables from .env
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
)

# Create in-memory conversation storage
checkpointer = InMemorySaver()

# Create the tool-using agent
agent = create_agent(
    model=llm,
    tools=[
        analyze_review,
        get_product_info
    ],
    system_prompt="""
You are a customer insights analyst specializing in clothing reviews.

Your job is to analyze customer clothing reviews and provide useful,
accurate insights.

You have access to two tools:

1. analyze_review
   - Analyzes Product Quality sentiment.
   - Analyzes Fit & Comfort sentiment.

2. get_product_info
   - Provides basic product information.

Use the appropriate tool when needed.

Do not invent information that is not present in the review.

When reporting review sentiment, use:

- Positive
- Negative
- Not Mentioned

Keep your final answers clear and concise.
""",
    checkpointer=checkpointer
)


def run_agent(user_input, thread_id="clothing-review-demo"):
    """
    Run the clothing review agent with conversation memory
    and log native tool-calling decisions.
    """

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        },
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    # Log native framework tool calls
    for message in response["messages"]:
        if hasattr(message, "tool_calls") and message.tool_calls:
            for call in message.tool_calls:
                print(
                    {
                        "tool": call["name"],
                        "arguments": call["args"]
                    }
                )

    return response