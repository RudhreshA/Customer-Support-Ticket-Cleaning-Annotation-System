import re
import pandas as pd
from textblob import TextBlob

class TextCleaner:
    def __init__(self):
        self.url_pattern = re.compile(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+')
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b')
        
    def remove_urls(self, text):
        return self.url_pattern.sub('[URL]', text)
    
    def remove_emails(self, text):
        return self.email_pattern.sub('[EMAIL]', text)
    
    def remove_phone_numbers(self, text):
        return self.phone_pattern.sub('[PHONE]', text)
    
    def remove_extra_whitespace(self, text):
        return ' '.join(text.split())
    
    def correct_spelling(self, text):
        blob = TextBlob(text)
        return str(blob.correct())
    
    def normalize_text(self, text):
        text = text.lower()
        text = re.sub(r'[^\w\s\[\]]', ' ', text)
        return text
    
    def clean_text(self, text, correct_spelling=False):
        text = self.remove_urls(text)
        text = self.remove_emails(text)
        text = self.remove_phone_numbers(text)
        text = self.remove_extra_whitespace(text)
        if correct_spelling:
            text = self.correct_spelling(text)
        text = self.normalize_text(text)
        return text
