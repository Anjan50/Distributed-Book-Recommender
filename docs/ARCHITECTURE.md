# System Architecture

## Overview

The GenAI Book Recommender System is built on a modular architecture that separates data processing, ML model inference, and user interface components.

## Components

### 1. Data Processing Layer
- **Purpose**: Clean and prepare book data
- **Location**: `notebooks/data-exploration.ipynb`
- **Technologies**: Pandas, NumPy

### 2. Vector Search Engine
- **Purpose**: Semantic similarity search
- **Location**: `notebooks/vector-search.ipynb`
- **Technologies**: ChromaDB, OpenAI Embeddings, LangChain

### 3. Classification Module
- **Purpose**: Zero-shot text classification
- **Location**: `notebooks/text-classification.ipynb`
- **Technologies**: OpenAI API, LangChain

### 4. Sentiment Analysis Module
- **Purpose**: Extract emotional tones
- **Location**: `notebooks/sentiment-analysis.ipynb`
- **Technologies**: OpenAI API, LangChain

### 5. User Interface
- **Purpose**: Interactive web application
- **Location**: `src/gradio-dashboard.py`
- **Technologies**: Gradio, Python

## Data Flow

```
User Query
    ↓
Gradio Interface
    ↓
Vector Search → ChromaDB
    ↓
LLM Processing (OpenAI)
    ↓
Results Aggregation
    ↓
Response to User
```

## Technology Stack

- **Backend**: Python 3.8+
- **ML Framework**: LangChain
- **Vector DB**: ChromaDB
- **LLM Provider**: OpenAI
- **Web Framework**: Gradio
- **Data Processing**: Pandas, NumPy

