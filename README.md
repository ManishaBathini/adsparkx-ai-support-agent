# Adsparkx AI Support Agent

## Project Overview

Adsparkx AI Support Agent is a persona-aware customer support system built using Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and human escalation workflows.

The system automatically detects customer personas, retrieves relevant information from a support knowledge base, generates adaptive responses, and escalates complex issues to human support representatives when necessary.

---

## Features

### Persona Detection

Supports three customer personas:

* Technical Expert
* Frustrated User
* Business Executive

### Retrieval-Augmented Generation (RAG)

* Loads support documents from a knowledge base
* Chunks documents for retrieval
* Generates embeddings using Sentence Transformers
* Stores embeddings in FAISS vector database
* Retrieves top-k relevant chunks

### Adaptive Response Generation

Responses are dynamically adjusted based on the detected persona.

### Escalation System

Escalates conversations involving:

* Refund requests
* Billing disputes
* Legal issues
* Fraud concerns
* Sensitive account issues

### Human Handoff Summary

Generates structured escalation summaries including:

* Persona
* User issue
* Retrieved documents
* Attempted actions
* Recommended next steps

### Streamlit User Interface

Interactive web-based support interface.

---

## Tech Stack

### Backend

* Python 3.11

### LLM

* Google Gemini 2.5 Flash

### Agent Framework

* LangChain

### Embeddings

* Sentence Transformers
* all-MiniLM-L6-v2

### Vector Database

* FAISS

### UI

* Streamlit

### Document Processing

* PyPDFLoader
* TextLoader

---

## Architecture Diagram

```text
User Query
    ↓
Persona Detection
    ↓
Knowledge Base Retrieval
    ↓
FAISS Similarity Search
    ↓
Response Generation
    ↓
Escalation Check
    ↓
Human Handoff Summary
```

---

## Persona Detection Strategy

The system uses Gemini to classify incoming messages into one of three personas.

### Technical Expert

Characteristics:

* Technical terminology
* API requests
* Configuration questions
* Troubleshooting requests

### Frustrated User

Characteristics:

* Emotional language
* Complaints
* Urgent requests

### Business Executive

Characteristics:

* Business-focused
* Outcome-driven
* Concise communication preferences

---

## RAG Pipeline Design

### Document Loading

Knowledge base documents are stored under the data directory.

Supported formats:

* Markdown (.md)
* PDF (.pdf)

### Chunking Strategy

* Chunk Size: 500
* Chunk Overlap: 50

### Embedding Model

Sentence Transformers:

```text
all-MiniLM-L6-v2
```

### Vector Database

FAISS is used for efficient similarity search.

### Retrieval Strategy

Top-k semantic similarity search is performed to retrieve the most relevant knowledge base chunks.

---

## Escalation Logic

The system escalates conversations when:

* Refund requests are detected
* Billing disputes occur
* Fraud-related issues arise
* Legal concerns are mentioned
* No relevant documentation is found

Escalation rules are configurable.

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd adsparkx-ai-agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Build Vector Database

```bash
py src/rag_pipeline.py
```

### Run Application

```bash
streamlit run app.py
```

---

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Example Queries

### Technical Expert

```text
Can you explain the API authentication failure and provide error details?
```

### Frustrated User

```text
I've tried everything and nothing works with my account login.
```

### Business Executive

```text
How does this issue impact operations and when will it be resolved?
```

### Billing Escalation

```text
I want a refund because I was charged twice.
```

### Security Issue

```text
I think my account has been hacked.
```

---

## Knowledge Base

The project contains support documentation including:

* Password Reset Guide
* Login Troubleshooting
* API Authentication
* Billing Policy
* Refund Policy
* Subscription Management
* Account Security
* Email Verification
* Two-Factor Authentication

Includes both Markdown and PDF documents.

---

## Known Limitations

* Single-turn conversations only
* Basic escalation rules
* No sentiment scoring
* No confidence scoring
* No conversation memory
* No human approval workflow

---

## Future Improvements

* Multi-turn conversation memory
* LangGraph workflow orchestration
* Confidence scoring
* Sentiment analysis
* Analytics dashboard
* Human approval workflow
* Feedback collection system
