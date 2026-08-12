# Zepto Data & AI Platform

A three-module capstone project that combines data engineering, analytics and machine learning, and an AI-powered support assistant.

## Project Structure

```text
zepto-data-project/
├── data_pipeline/
├── analytics/
├── support_assistant/
├── requirements.txt
└── README.md
```

## Module 1 — Data Pipeline

The `data_pipeline` module builds a complete data-engineering workflow using book data.

It includes:

* Web scraping with `requests` and `BeautifulSoup`
* Data cleaning with `pandas`
* GBP to INR price conversion
* SQLite database creation
* Normalized `books` and `categories` tables
* SQL analysis queries
* Query output generation
* Jupyter pipeline notebook

Main outputs include:

```text
data_pipeline/books.csv
data_pipeline/books.db
data_pipeline/queries.sql
data_pipeline/query_outputs.txt
data_pipeline/pipeline.ipynb
```

## Module 2 — Analytics and Machine Learning

The `analytics` module performs exploratory data analysis and predictive modeling using the Titanic dataset.

It includes:

* Missing-value analysis
* Data cleaning
* Duplicate checking
* Statistical summaries
* Univariate and bivariate analysis
* Correlation heatmap
* Feature engineering
* Stratified train/test split
* Training-only preprocessing
* Logistic Regression
* Decision Tree
* Random Forest
* Confusion matrices
* Accuracy, Precision, Recall, F1 and ROC/AUC
* Class imbalance comparison
* SMOTE
* Random Forest GridSearchCV
* OOB score
* Fare regression
* MAE, RMSE, R² and Adjusted R²
* Residual analysis
* Saved complete machine-learning pipeline

Main outputs include:

```text
analytics/eda_01.ipynb
analytics/modeling_02.ipynb
analytics/titanic.csv
analytics/titanic_cleaned.csv
analytics/best_pipeline.joblib
```

## Module 3 — Support Assistant

The `support_assistant` module implements an offline-first Zepto policy support assistant.

It uses:

* 8 policy documents
* `sentence-transformers`
* `all-MiniLM-L6-v2`
* ChromaDB
* LangGraph
* Pydantic
* FastAPI
* Docker

### RAG Architecture

The support assistant follows this flow:

```text
Ingestion
   |
   v
8 policy documents
   |
   v
Embedding
all-MiniLM-L6-v2
   |
   v
ChromaDB
   |
   v
Retrieval
Top-3 similar policy documents
   |
   v
LangGraph routing
   |
   +---------------------------+
   |                           |
   v                           v
policy_question          general_question
   |                           |
   v                           v
retrieve_and_answer      direct_answer
   |                           |
   v                           v
Grounded response        Fixed support response
   |
   v
Pydantic JSON response
```

### RAG Stages

**Ingestion:**
The policy text files inside `support_assistant/docs/` are loaded by `chroma_db.py`.

**Embedding:**
`embeddings.py` uses `all-MiniLM-L6-v2` to generate local vector embeddings.

**Retrieval:**
`chroma_db.py` stores and retrieves vectors from the `zepto_support_policies` ChromaDB collection using cosine similarity.

**Generation:**
`graph.py` routes each query through LangGraph.

The required nodes are:

```text
classify_intent
retrieve_and_answer
direct_answer
```

### MOCK_LLM Behaviour

The default graded mode is:

```text
MOCK_LLM=1
```

or the variable may be left unset.

In this mode:

* No external LLM API is called.
* Intent classification uses deterministic keyword matching.
* Policy questions perform real ChromaDB retrieval.
* General questions return a fixed canned response.
* Output is generated deterministically.

When `MOCK_LLM=0`, the project structure allows an optional real-LLM path to be added without affecting the offline graded baseline.

### API

Run locally:

```bash
cd support_assistant
uvicorn main:app --host 127.0.0.1 --port 8000
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

Required endpoint:

```text
POST /ask
```

Example request:

```json
{
  "query": "What is the delivery fee?"
}
```

Example response:

```json
{
  "answer": "Based on the retrieved context: ...",
  "sources": [
    "doc_01",
    "doc_05",
    "doc_02"
  ],
  "confidence": 1.0
}
```

General-query example:

```json
{
  "query": "What is the capital of France?"
}
```

Response:

```json
{
  "answer": "I can only answer questions about Zepto policies right now.",
  "sources": [],
  "confidence": 1.0
}
```

## Docker

Build the Module 3 Docker image:

```bash
docker build -t zepto-support-assistant ./support_assistant
```

Run:

```bash
docker run --name zepto-support-container -p 7860:7860 zepto-support-assistant
```

Docker Swagger:

```text
http://127.0.0.1:7860/docs
```

The Dockerized `POST /ask` endpoint was tested successfully with HTTP status `200`.

## Technologies Used

* Python
* Pandas
* NumPy
* Requests
* BeautifulSoup
* SQLite
* Matplotlib
* Seaborn
* Scikit-learn
* imbalanced-learn
* Joblib
* Sentence Transformers
* ChromaDB
* LangGraph
* FastAPI
* Pydantic
* Uvicorn
* Docker

## Modules

```text
Module 1: Data Engineering Pipeline
Module 2: Analytics and Machine Learning
Module 3: AI Support Assistant
```

Each module is contained inside the same repository and documented separately with its own README where applicable.
