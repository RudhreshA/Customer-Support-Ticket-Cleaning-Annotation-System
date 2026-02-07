import spacy

class NERAnnotator:
    def __init__(self, model='en_core_web_sm'):
        try:
            self.nlp = spacy.load(model)
        except OSError:
            print(f"Model {model} not found. Run: python -m spacy download {model}")
            raise
    
    def extract_entities(self, text):
        doc = self.nlp(text)
        entities = [(ent.text, ent.label_) for ent in doc.ents]
        return entities
    
    def annotate_text(self, text):
        doc = self.nlp(text)
        annotations = {
            'entities': [(ent.text, ent.label_, ent.start_char, ent.end_char) for ent in doc.ents],
            'tokens': [token.text for token in doc],
            'pos_tags': [(token.text, token.pos_) for token in doc]
        }
        return annotations
