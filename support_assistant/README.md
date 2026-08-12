# Zepto Support Assistant

Module 3 implements an offline-first customer support assistant for Zepto policy questions using local embeddings, ChromaDB, LangGraph, Pydantic, and FastAPI.

## Features

- Exactly 8 Zepto policy documents
- Local embeddings using `all-MiniLM-L6-v2`
- Persistent ChromaDB vector database
- Cosine-similarity retrieval
- LangGraph-based query routing
- Deterministic offline `MOCK_LLM` mode
- Pydantic validated API responses
- FastAPI `POST /ask` endpoint
- Docker support
- No paid LLM API required for the graded baseline

## Project Structure

```text
support_assistant/
├── docs/
│   ├── doc_01.txt
│   ├── doc_02.txt
│   ├── doc_03.txt
│   ├── doc_04.txt
│   ├── doc_05.txt
│   ├── doc_06.txt
│   ├── doc_07.txt
│   └── doc_08.txt
├── chroma_db/
├── chroma_db.py
├── embeddings.py
├── graph.py
├── main.py
├── models.py
├── prompts.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Architecture

```text
User Query
    |
    v
FastAPI POST /ask
    |
    v
LangGraph StateGraph
    |
    v
classify_intent
    |
    +-----------------------------+
    |                             |
    v                             v
policy_question             general_question
    |                             |
    v                             v
retrieve_and_answer          direct_answer
    |                             |
    v                             v
MiniLM Embedding          Canned Offline Response
    |
    v
ChromaDB
    |
    v
Top-3 Policy Documents
    |
    v
Structured JSON Response
```

## LangGraph Nodes

The workflow contains three main nodes:

1. `classify_intent`
2. `retrieve_and_answer`
3. `direct_answer`

`classify_intent` determines whether the user query is a Zepto policy question or a general question.

Policy questions are routed to `retrieve_and_answer`, where real ChromaDB retrieval is performed.

General questions are routed to `direct_answer`.

## Mock LLM Mode

The application defaults to offline mock mode.

```text
MOCK_LLM=1
```

If `MOCK_LLM` is unset, mock mode is also used.

In mock mode, no external LLM API call is made.

Intent classification uses deterministic keyword matching for terms such as:

```text
delivery
return
refund
membership
tracking
cancel
gift card
support hours
```

For a policy question, real ChromaDB retrieval is performed and the response begins with:

```text
Based on the retrieved context:
```

For a general question, the application returns:

```text
I can only answer questions about Zepto policies right now.
```

## Prompt Design

The structured prompt follows:

```text
ROLE
CONTEXT
TASK
NEGATIVE CONSTRAINT
FORMAT
LENGTH
FEW-SHOT EXAMPLE
```

The prompt explicitly instructs the assistant not to invent Zepto policies or use information outside the retrieved context.

## Response Schema

The `/ask` endpoint returns:

```json
{
  "answer": "string",
  "sources": ["doc_01"],
  "confidence": 1.0
}
```

`confidence` is validated to remain between `0.0` and `1.0`.

## Install Dependencies

From the project virtual environment:

```bash
python -m pip install -r support_assistant/requirements.txt
```

## Build the ChromaDB Index

From the project root:

```bash
python support_assistant/chroma_db.py
```

The expected collection contains exactly 8 documents.

## Run Locally

Move into the support assistant directory:

```bash
cd support_assistant
```

Run FastAPI:

```bash
uvicorn main:app --host 127.0.0.1 --port 8000
```

Open Swagger documentation at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

### POST /ask

Request:

```json
{
  "query": "What is the delivery fee?"
}
```

## Example 1 - Policy Retrieval

Request:

```json
{
  "query": "What is the delivery fee?"
}
```

Raw JSON response from the tested mock-mode API:

```json
{
  "answer": "Based on the retrieved context: Zepto delivers grocery and household essentials to serviceable pin codes within 10 to 30 minutes of order confirmation, depending on the customer's delivery zone and current order volume. Standard del",
  "sources": [
    "doc_01",
    "doc_05",
    "doc_02"
  ],
  "confidence": 1
}
```

The top retrieved source is `doc_01`, which contains the delivery policy.

## Example 2 - General Question

Request:

```json
{
  "query": "What is the capital of France?"
}
```

Raw JSON response from the tested mock-mode API:

```json
{
  "answer": "I can only answer questions about Zepto policies right now.",
  "sources": [],
  "confidence": 1
}
```

## Docker

Build the Docker image from the project root:

```bash
docker build -t zepto-support-assistant ./support_assistant
```

Run the container:

```bash
docker run --name zepto-support-container -p 7860:7860 zepto-support-assistant
```

Open Docker Swagger documentation at:

```text
http://127.0.0.1:7860/docs
```

The Dockerized `/ask` endpoint was tested successfully with HTTP status `200`.

## Technology Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- LangGraph
- ChromaDB
- Sentence Transformers
- `all-MiniLM-L6-v2`
- Docker

## Offline-First Design

The graded baseline is designed to work without a paid LLM API.

Local MiniLM embeddings and ChromaDB perform real semantic retrieval, while deterministic mock-mode logic handles routing and response generation.

This makes the support assistant reproducible and suitable for offline evaluation.