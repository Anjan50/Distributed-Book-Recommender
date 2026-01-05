# Setup Guide

## Initial Setup

### Step 1: Environment Preparation
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Keys
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Step 4: Prepare Data
1. Place your book dataset in the `data/` directory
2. Ensure data is in a supported format (CSV, JSON, etc.)
3. Update data paths in notebooks if necessary

## Running the Application

### Development Mode
```bash
cd src
python gradio-dashboard.py
```

### Troubleshooting

#### Issue: Import errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install --upgrade -r requirements.txt
```

#### Issue: API key not found
**Solution**: Check that `.env` file exists and contains `OPENAI_API_KEY`

#### Issue: ChromaDB connection errors
**Solution**: Ensure ChromaDB is properly installed and initialized

## Next Steps

1. Run `notebooks/data-exploration.ipynb` to explore your data
2. Run `notebooks/vector-search.ipynb` to create embeddings
3. Run `notebooks/text-classification.ipynb` to classify books
4. Run `notebooks/sentiment-analysis.ipynb` to analyze emotions
5. Launch the Gradio dashboard to interact with the system

