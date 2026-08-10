# Part 4 — Customer Insights AI Agent

## 1. Project Overview

This project implements an AI-powered customer insights agent designed to analyze customer clothing reviews and provide useful product-level insights.

The agent uses Google Gemini through LangChain and supports tool calling, product information retrieval, conversation memory, checkpointing, and bounded execution.

The main goal is to demonstrate how an AI agent can use specialized tools to analyze customer feedback in a structured and reliable way.

---

## 2. Objective

The objective of this project is to build an intelligent clothing-review analysis system that can:

* Analyze customer reviews.
* Identify sentiment related to **Product Quality**.
* Identify sentiment related to **Fit & Comfort**.
* Retrieve basic product information when requested.
* Select and use the appropriate tool automatically.
* Maintain conversation context across multiple turns.
* Use checkpointing to maintain conversation state.
* Demonstrate controlled agent execution.

---

## 3. Technologies Used

* Python
* LangChain
* LangGraph
* Google Gemini API
* Jupyter Notebook
* python-dotenv

---

## 4. Project Structure

```text
project_part4/
│
├── agent/
│   ├── __init__.py
│   ├── agent.py
│   └── tools.py
│
├── notebooks/
│   └── part4_agent_demo.ipynb
│
├
├── .gitignore
└── README.md
```

### Main Components

**`agent/tools.py`**

Contains the specialized tools used by the AI agent:

* `analyze_review`
* `get_product_info`

**`agent/agent.py`**

Contains the Google Gemini-powered agent, tool-calling configuration, conversation memory, and checkpointing setup.

**`agent/__init__.py`**

Marks the `agent` directory as a Python package.

**`notebooks/part4_agent_demo.ipynb`**

Contains demonstrations and experiments for:

* Tool testing
* AI agent execution
* Conversation memory
* Checkpointing
* End-to-end review analysis

**`.env`**

Stores environment variables such as the Gemini API key. This file should not be committed to GitHub.

---

## 5. Review Analysis Tool

The `analyze_review` tool analyzes two aspects of a clothing review:

### Product Quality

Determines whether the review expresses:

* Positive sentiment
* Negative sentiment
* Not Mentioned

### Fit & Comfort

Determines whether the review expresses:

* Positive sentiment
* Negative sentiment
* Not Mentioned

The analysis uses only information explicitly present in the customer review.

### Example

Review:

> "The dress is made from excellent quality fabric and feels very soft. However, the fit is too tight around the waist and uncomfortable."

Result:

```text
Product Quality: Positive
Fit & Comfort: Negative
```

---

## 6. Product Information Tool

The `get_product_info` tool provides basic available information about a requested clothing product.

For example:

```text
Tell me what product information is available for
"Classic Cotton Dress".
```

The agent can identify the appropriate tool and retrieve the available product information.

Example output:

```text
Product information requested for: Classic Cotton Dress
Use the customer review and available product data to provide relevant insights.
```

---

## 7. AI Agent and Tool Calling

The project uses a Google Gemini model through LangChain's agent framework.

The agent has access to multiple tools and decides which tool should be used based on the user's request.

The project demonstrates native tool calling, where the model can produce a tool call containing:

* Tool name
* Tool arguments

For example:

```text
{
    "tool": "analyze_review",
    "arguments": {
        "review": "The shirt is made of poor quality material..."
    }
}
```

The selected tool is then executed and its result is returned to the agent.

---

## 8. Conversation Memory

The project demonstrates multi-turn conversation handling using LangGraph checkpointing.

A thread identifier is used when invoking the agent so that conversation history can be associated with a specific conversation.

For example:

### Turn 1

```text
The shirt is made from high-quality cotton and feels very soft.
The fit is comfortable and true to size.
```

### Turn 2

```text
What did the customer think about the fit?
```

Because both interactions use the same thread ID, the agent can maintain the conversation context.

This demonstrates how an agent can handle multiple interactions within the same conversation.

---

## 9. Checkpointing

The agent is configured with LangGraph's `InMemorySaver` checkpointer.

A thread identifier is supplied when invoking the agent:

```python
thread_id = "clothing-review-demo"
```

This allows conversation state to be associated with a particular conversation thread during execution.

The project therefore demonstrates how checkpointing can be used to support multi-turn agent interactions.

---

## 10. Agent Execution and Tool-Call Logging

The agent is designed to use the available tools based on the user's request. The LangChain agent framework manages the interaction between the language model and the specialized tools.

The implementation also logs native tool-calling decisions, including the selected tool and its arguments.

For example:

```text
{
    "tool": "analyze_review",
    "arguments": {
        "review": "The dress has excellent fabric quality..."
    }
}
```

This logging provides visibility into the agent's tool-selection and tool-use decisions during development and testing.

---

## 11. Error Handling and Development Testing

During development, the project was tested for:

* Tool imports
* Tool execution
* Product information retrieval
* Agent imports
* Agent tool calling
* Conversation memory
* Checkpoint configuration
* Package structure

The local tools were successfully tested independently of the Gemini API.

During agent testing, a Gemini API free-tier quota limitation was encountered:

```text
429 RESOURCE_EXHAUSTED
```

This was an API quota limitation rather than a Python or project-structure error.

---

## 12. Example End-to-End Analysis

### Customer Review

```text
The dress has excellent fabric quality,
but the fit is too tight.
```

### Agent Analysis

```text
Product Quality: Positive
Fit & Comfort: Negative
```

The result correctly identifies positive product-quality feedback while recognizing the negative fit-related feedback.

---

## 13. How to Run the Project

### Step 1 — Install Dependencies

From the Part 4 project directory, create a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the pinned dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

The exact dependency versions used by the project are listed in `requirements.txt`.

### Step 2 — Configure the API Key

Create a local `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

The API key must not be committed to GitHub.

The `.env` file is excluded through `.gitignore`.

### Step 3 — Run the Notebook

Open:

```text
notebooks/part4_agent_demo.ipynb
```

Run the cells in order to reproduce the demonstrations.

Some agent demonstrations require an available Gemini API quota. If the Gemini free-tier quota is exhausted, the agent may return a `429 RESOURCE_EXHAUSTED` error even though the project code is correctly configured.
