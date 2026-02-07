import pandas as pd
from text_cleaner import TextCleaner
from text_preprocessor import TextPreprocessor
from ner_annotator import NERAnnotator
from ticket_classifier import TicketClassifier

class TicketProcessingPipeline:
    def __init__(self):
        self.cleaner = TextCleaner()
        self.preprocessor = TextPreprocessor()
        self.ner = NERAnnotator()
        self.classifier = TicketClassifier()
    
    def process_ticket(self, text, correct_spelling=False):
        cleaned_text = self.cleaner.clean_text(text, correct_spelling)
        tokens = self.preprocessor.preprocess(cleaned_text)
        entities = self.ner.extract_entities(text)
        category = self.classifier.classify_category(text)
        urgency = self.classifier.classify_urgency(text)
        
        return {
            'original_text': text,
            'cleaned_text': cleaned_text,
            'tokens': tokens,
            'entities': entities,
            'category': category,
            'urgency': urgency
        }
    
    def process_dataframe(self, df, text_column='description', correct_spelling=False):
        results = []
        
        for idx, row in df.iterrows():
            text = row[text_column]
            result = self.process_ticket(text, correct_spelling)
            result['ticket_id'] = row.get('ticket_id', idx)
            results.append(result)
        
        return pd.DataFrame(results)
    
    def save_results(self, df, output_path):
        df.to_csv(output_path, index=False)
        print(f"Results saved to {output_path}")
