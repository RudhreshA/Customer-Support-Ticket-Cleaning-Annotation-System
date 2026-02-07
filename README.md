# Customer Support Ticket Cleaning & Annotation System

A comprehensive NLP pipeline for cleaning, preprocessing, and annotating customer support tickets for downstream classification tasks.

## 📋 Problem Statement

A SaaS company receives thousands of customer support tickets daily through email and chat platforms. These tickets contain unstructured text, spelling mistakes, irrelevant information, and inconsistent formatting. This project provides an automated solution for text cleaning and annotation to enable efficient ticket processing and classification.

## 🎯 Project Objectives

- Clean noisy text data (remove URLs, emails, phone numbers)
- Perform tokenization, lemmatization, and stop-word removal
- Apply Named Entity Recognition (NER)
- Create labeled datasets for classification tasks
- Automate ticket categorization and urgency detection

## 🏗️ Project Structure

```
customer-support-ticket-system/
├── data/
│   └── support_tickets.csv          # Sample ticket data
├── src/
│   ├── text_cleaner.py              # Text cleaning module
│   ├── text_preprocessor.py         # Tokenization & preprocessing
│   ├── ner_annotator.py             # Named Entity Recognition
│   ├── ticket_classifier.py         # Ticket classification
│   └── pipeline.py                  # Main processing pipeline
├── notebooks/
│   └── demo.ipynb                   # Interactive demonstration
├── output/
│   └── processed_tickets.csv        # Processed results
├── requirements.txt                 # Project dependencies
├── main.py                          # Main execution script
└── README.md                        # Documentation
```

## 🔧 System Requirements

- Python 3.8+
- spaCy
- NLTK
- Pandas
- TextBlob
- Jupyter (optional, for notebooks)

## 📦 Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Download spaCy Model

```bash
python -m spacy download en_core_web_sm
```

### Step 3: Download NLTK Data

The system will automatically download required NLTK resources on first run.

## 🚀 Usage

### Option 1: Run Main Script

```bash
python main.py
```

### Option 2: Use Jupyter Notebook

```bash
jupyter notebook notebooks/demo.ipynb
```

### Option 3: Use as Library

```python
from src.pipeline import TicketProcessingPipeline
import pandas as pd

# Load data
df = pd.read_csv('data/support_tickets.csv')

# Initialize pipeline
pipeline = TicketProcessingPipeline()

# Process tickets
results = pipeline.process_dataframe(df, text_column='description')

# Save results
pipeline.save_results(results, 'output/processed_tickets.csv')
```

## 🔍 Pipeline Components

### 1. Text Cleaner (`text_cleaner.py`)
- Removes URLs, emails, phone numbers
- Normalizes whitespace
- Optional spelling correction
- Text normalization

### 2. Text Preprocessor (`text_preprocessor.py`)
- Tokenization using NLTK
- Stop-word removal
- Lemmatization
- Returns clean tokens

### 3. NER Annotator (`ner_annotator.py`)
- Named Entity Recognition using spaCy
- Extracts entities (PERSON, ORG, DATE, etc.)
- POS tagging support

### 4. Ticket Classifier (`ticket_classifier.py`)
- Automatic category classification
  - login_auth
  - billing
  - technical
  - feature_request
  - data_issue
  - spam
- Urgency level detection (critical, high, medium, low)

### 5. Pipeline (`pipeline.py`)
- Integrates all components
- Batch processing support
- CSV export functionality

## 📊 Output Format

The processed tickets include:
- `ticket_id`: Original ticket identifier
- `original_text`: Raw ticket text
- `cleaned_text`: Cleaned and normalized text
- `tokens`: Preprocessed tokens (list)
- `entities`: Named entities (list of tuples)
- `category`: Classified category
- `urgency`: Urgency level

## 📈 Example Results

**Input:**
```
"Hi I cant login to my acccount. Ive tried reseting my pasword but didnt recieve any email. Plz help ASAP!!!"
```

**Output:**
```python
{
    'cleaned_text': 'hi i cant login to my acccount ive tried reseting my pasword but didnt recieve any email plz help asap',
    'tokens': ['hi', 'cant', 'login', 'acccount', 'ive', 'tried', 'reseting', ...],
    'entities': [],
    'category': 'login_auth',
    'urgency': 'critical'
}
```

## 🎓 Learning Outcomes

- Text preprocessing techniques for NLP
- Named Entity Recognition implementation
- Building end-to-end NLP pipelines
- Data annotation for machine learning
- Text classification strategies

## 🔮 Future Enhancements

- Machine learning-based classification
- Sentiment analysis integration
- Multi-language support
- Real-time processing API
- Advanced entity extraction
- Automated response suggestions

## 📝 Notes

- Spelling correction is optional (can slow processing)
- spaCy model must be downloaded before use
- Sample data includes 15 realistic support tickets
- Pipeline is modular and extensible

## 🤝 Contributing

This is an educational project for the "Time Series Forecasting and Text Analysis using NLP" course.

## 📄 License

Educational use only.
