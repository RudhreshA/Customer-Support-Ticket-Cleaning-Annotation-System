# Quick Start Guide

## Installation (Choose one method)

### Method 1: Automated Setup (Recommended)
```bash
python setup.py
```

### Method 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm
```

## Running the Project

### 1. Process All Tickets
```bash
python main.py
```

### 2. Interactive Notebook
```bash
jupyter notebook notebooks/demo.ipynb
```

### 3. Custom Processing
```python
from src.pipeline import TicketProcessingPipeline
import pandas as pd

# Load your data
df = pd.read_csv('data/support_tickets.csv')

# Process
pipeline = TicketProcessingPipeline()
results = pipeline.process_dataframe(df)

# Save
results.to_csv('output/results.csv', index=False)
```

## Project Components

| Module | Purpose |
|--------|---------|
| `text_cleaner.py` | Remove noise (URLs, emails, phones) |
| `text_preprocessor.py` | Tokenize, lemmatize, remove stopwords |
| `ner_annotator.py` | Extract named entities |
| `ticket_classifier.py` | Classify category & urgency |
| `pipeline.py` | Integrate all components |

## Expected Output

After running `main.py`, you'll see:
- Processing progress
- Category distribution
- Urgency distribution
- Sample processed ticket
- Output saved to `output/processed_tickets.csv`

## Troubleshooting

**Issue:** spaCy model not found
```bash
python -m spacy download en_core_web_sm
```

**Issue:** NLTK data missing
- The system auto-downloads on first run
- Or manually: `python -c "import nltk; nltk.download('all')"`

**Issue:** Import errors
```bash
pip install --upgrade -r requirements.txt
```

## Next Steps

1. ✅ Run `python setup.py`
2. ✅ Run `python main.py`
3. ✅ Check `output/processed_tickets.csv`
4. ✅ Explore `notebooks/demo.ipynb`
5. ✅ Modify for your own data

## Key Features

✓ Text cleaning & normalization
✓ Tokenization & lemmatization
✓ Named Entity Recognition
✓ Automatic categorization
✓ Urgency detection
✓ Batch processing
✓ CSV export
