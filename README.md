# 📚 GenAI Book Recommender System

A sophisticated semantic book recommendation system powered by Large Language Models (LLMs) and vector search technology. This project demonstrates advanced NLP techniques including text classification, sentiment analysis, and semantic search to provide intelligent book recommendations.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

## 🎯 Project Overview

This project implements a comprehensive book recommendation system that uses:
- **Semantic Vector Search** for finding similar books based on natural language queries
- **Zero-shot Text Classification** to categorize books as fiction/non-fiction
- **Sentiment Analysis** to extract emotional tones from book descriptions
- **Interactive Web Interface** built with Gradio for user interaction

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface (Gradio)                   │
│                  ┌──────────────────────┐                    │
│                  │  Book Query Input    │                    │
│                  │  Filters & Sorting   │                    │
│                  └──────────┬───────────┘                    │
└──────────────────────────────┼───────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                    Recommendation Engine                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Vector Search│  │ Classification│  │  Sentiment   │      │
│  │   (ChromaDB) │  │   (Zero-shot) │  │  Analysis    │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
│         └──────────────────┼──────────────────┘              │
│                            │                                  │
│                  ┌─────────▼─────────┐                        │
│                  │  LLM Processing   │                        │
│                  │   (OpenAI API)    │                        │
│                  └─────────┬─────────┘                        │
└────────────────────────────┼──────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                    Vector Database (ChromaDB)                 │
│              ┌──────────────────────────────┐                │
│              │  Book Embeddings & Metadata  │                │
│              └──────────────────────────────┘                │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
Distributed Book Recommender/
│
├── 📂 notebooks/              # Jupyter notebooks for analysis
│   ├── data-exploration.ipynb        # Data cleaning and exploration
│   ├── vector-search.ipynb           # Vector database creation
│   ├── text-classification.ipynb     # Zero-shot classification
│   └── sentiment-analysis.ipynb      # Emotion extraction
│
├── 📂 src/                    # Source code
│   └── gradio-dashboard.py           # Web application interface
│
├── 📂 data/                   # Data files (add your dataset here)
│   └── (book dataset files)
│
├── 📂 docs/                    # Documentation
│   └── (additional documentation)
│
├── 📂 scripts/                 # Utility scripts
│   └── extract_requirements.py
│
├── 📄 requirements.txt        # Python dependencies
├── 📄 .gitignore              # Git ignore rules
└── 📄 README.md               # This file
```

## 🚀 Features

### 1. **Semantic Vector Search**
- Uses ChromaDB for efficient similarity search
- Converts book descriptions to embeddings using LLMs
- Enables natural language queries (e.g., "a book about revenge")

### 2. **Text Classification**
- Zero-shot classification using LLMs
- Automatically categorizes books as Fiction/Non-Fiction
- No training data required

### 3. **Sentiment Analysis**
- Extracts emotional tones from book descriptions
- Identifies emotions like suspense, joy, sadness
- Enables sorting by emotional content

### 4. **Interactive Dashboard**
- User-friendly Gradio interface
- Real-time book recommendations
- Filtering and sorting capabilities

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key (for LLM features)
- pip package manager

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Distributed Book Recommender"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

5. **Prepare your data**
   - Place your book dataset in the `data/` directory
   - Update the data loading paths in the notebooks if needed

## 📖 Usage

### Running the Web Application

1. **Start the Gradio dashboard**
   ```bash
   cd src
   python gradio-dashboard.py
   ```

2. **Access the interface**
   - Open your browser and navigate to the URL shown in the terminal
   - Typically: `http://127.0.0.1:7860`

### Using the Notebooks

1. **Data Exploration**
   - Open `notebooks/data-exploration.ipynb`
   - Run cells to clean and explore your book dataset

2. **Vector Search Setup**
   - Open `notebooks/vector-search.ipynb`
   - Create embeddings and build the vector database

3. **Text Classification**
   - Open `notebooks/text-classification.ipynb`
   - Classify books using zero-shot classification

4. **Sentiment Analysis**
   - Open `notebooks/sentiment-analysis.ipynb`
   - Extract emotions from book descriptions

## 🔧 Key Technologies

- **LangChain**: Framework for LLM applications
- **ChromaDB**: Vector database for similarity search
- **OpenAI API**: For embeddings and text processing
- **Gradio**: Web interface framework
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Matplotlib/Seaborn**: Data visualization

## 📊 Workflow Diagram

```
┌─────────────────┐
│  Raw Book Data  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Data Cleaning   │ ◄─── data-exploration.ipynb
│ & Exploration  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Create Embeddings│ ◄─── vector-search.ipynb
│ & Vector DB     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Classify Books  │ ◄─── text-classification.ipynb
│ (Fiction/Non-F) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Analyze Sentiment│ ◄─── sentiment-analysis.ipynb
│ (Emotions)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Gradio Dashboard│ ◄─── gradio-dashboard.py
│  (User Interface)│
└─────────────────┘
```

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Semantic search implementation
- ✅ Vector database creation and management
- ✅ Zero-shot classification with LLMs
- ✅ Sentiment analysis using NLP
- ✅ Building interactive ML applications
- ✅ Data preprocessing and cleaning
- ✅ LLM integration and API usage

## 📝 Example Queries

- "Find books about artificial intelligence"
- "Show me suspenseful mystery novels"
- "Recommend a joyful fiction book"
- "Books similar to 'The Great Gatsby'"

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **FreeCodeCamp** - "Build a Semantic Book Recommender with LLMs – Full Course"
- OpenAI for providing the API
- ChromaDB team for the vector database solution

## 📧 Contact

For questions or suggestions, please open an issue in the repository.

---

**Note**: Make sure to set up your OpenAI API key before running the application. The system requires API access for LLM-based features.
