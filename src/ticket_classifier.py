import re

class TicketClassifier:
    def __init__(self):
        self.categories = {
            'login_auth': ['login', 'password', 'reset', 'locked', 'authentication', 'access'],
            'billing': ['billing', 'charge', 'refund', 'invoice', 'payment', 'subscription'],
            'technical': ['crash', 'error', 'bug', 'slow', 'performance', 'not working'],
            'feature_request': ['feature', 'request', 'integration', 'api', 'documentation'],
            'data_issue': ['data', 'loss', 'missing', 'export', 'import'],
            'spam': ['spam', 'buy', 'cheap', 'click here', 'amazing deals']
        }
        
        self.urgency_keywords = {
            'critical': ['urgent', 'critical', 'disaster', 'immediately', 'asap', 'all caps'],
            'high': ['important', 'soon', 'frustrated', 'need help'],
            'medium': ['question', 'issue', 'problem'],
            'low': ['info', 'information', 'wondering']
        }
    
    def classify_category(self, text):
        text_lower = text.lower()
        scores = {}
        
        for category, keywords in self.categories.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[category] = score
        
        return max(scores, key=scores.get) if max(scores.values()) > 0 else 'general'
    
    def classify_urgency(self, text):
        text_lower = text.lower()
        
        if text.isupper() or '!!!' in text:
            return 'critical'
        
        for urgency, keywords in self.urgency_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                return urgency
        
        return 'low'
