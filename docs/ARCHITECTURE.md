# Agentic Financial Risk Investigation System

## 1. Project Overview
An AI-based financial risk investigation system that analyzes synthetic transaction data and retrieves supporting evidence.

## 2. Architecture

### Data Layer
- Synthetic transaction generation
- Data cleaning and feature engineering
- Evidence record generation

### Agent Layer
- Investigation Agent
- Root Cause Agent
- Evidence Verification Agent
- Summary Agent

### Retrieval Layer
- Sentence Transformers
- FAISS vector database
- Similar evidence retrieval

### Graph Layer
- Neo4j
- Customer, Transaction, Merchant and Device nodes
- Relationship-based investigation

### Backend
- FastAPI
- REST API for transaction investigation

### Frontend
- Streamlit
- Transaction search and investigation results

## 3. Investigation Workflow
1. User enters a transaction ID.
2. Backend receives the request.
3. Neo4j retrieves related entities.
4. FAISS retrieves similar evidence.
5. Results are combined.
6. Streamlit displays the investigation context.

## 4. Technology Stack
- Python
- Pandas
- Sentence Transformers
- FAISS
- Neo4j
- LangGraph
- FastAPI
- Streamlit

## 5. Data and Safety
- Uses synthetic data.
- Similarity scores are not fraud probabilities.
- Risk flags are not confirmed fraud.
- Investigation results require human review.