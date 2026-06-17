import os
import urllib.request
import csv
import spacy
from typing import Dict, List, Set, Tuple

OXFORD_CSV_URL = "https://raw.githubusercontent.com/nalgeon/words/main/data/oxford-5k.csv"
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
CSV_PATH = os.path.join(DATA_DIR, "oxford-5k.csv")

class NLPService:
    def __init__(self):
        self.nlp = None
        self.word_levels: Dict[str, str] = {}
        self._initialize()

    def _initialize(self):
        # Ensure data directory exists
        os.makedirs(DATA_DIR, exist_ok=True)
        
        # Download Oxford 5k CSV if not exists
        if not os.path.exists(CSV_PATH):
            print(f"Downloading Oxford 5k word list from {OXFORD_CSV_URL}...")
            try:
                # Use a custom User-Agent to avoid HTTP 403 Forbidden errors if GitHub blocks simple urllib scripts
                req = urllib.request.Request(
                    OXFORD_CSV_URL, 
                    headers={'User-Agent': 'Mozilla/5.0'}
                )
                with urllib.request.urlopen(req) as response, open(CSV_PATH, 'wb') as out_file:
                    out_file.write(response.read())
                print("Download completed.")
            except Exception as e:
                print(f"Error downloading Oxford list: {e}")
        
        # Load Oxford list from CSV
        if os.path.exists(CSV_PATH):
            try:
                with open(CSV_PATH, mode="r", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        word = row.get("word", "").strip().lower()
                        level = row.get("level", "").strip().lower()
                        if word and level:
                            self.word_levels[word] = level
            except Exception as e:
                print(f"Error reading Oxford CSV: {e}")
        
        # Load spaCy English model
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except Exception as e:
            print(f"Error loading spaCy model: {e}")

    def analyze_text(self, text: str) -> List[Dict]:
        if not self.nlp:
            raise RuntimeError("spaCy model is not loaded.")
        
        doc = self.nlp(text)
        
        # Map word -> token information and set of context sentences (to prevent duplicates)
        extracted_words: Dict[str, Dict] = {}
        
        for sent in doc.sents:
            sentence_text = sent.text.strip().replace("\n", " ")
            for token in sent:
                # Filter out stop words, punctuations, and non-alphabetic characters
                if token.is_stop or token.is_punct or not token.is_alpha:
                    continue
                
                # Get lemmatized lowercase form
                lemma = token.lemma_.lower()
                
                # Check level in Oxford 5k
                level = self.word_levels.get(lemma)
                if level in ("b2", "c1"):
                    if lemma not in extracted_words:
                        extracted_words[lemma] = {
                            "word": lemma,
                            "level": level.upper(),
                            "pos": token.pos_,
                            "sentences": set()
                        }
                    extracted_words[lemma]["sentences"].add(sentence_text)
        
        # Convert sentences set to list for JSON serialization
        result = []
        for word_info in extracted_words.values():
            word_info["sentences"] = list(word_info["sentences"])
            result.append(word_info)
            
        return result

# Singleton instance
nlp_service = NLPService()
