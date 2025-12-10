from transformers import pipeline
from app.utils import measure_time, calculate_summary_length

class Summarizer:
    def __init__(self):
        self.model = pipeline("summarization", model="google/pegasus-large")
    
    @measure_time
    def summarize(self, text: str, length: str = "medium") -> str:
        word_count = len(text.split())
        params = calculate_summary_length(word_count, length)

        # FIXED: Pegasus-safe generation settings
        summary = self.model(
            text,
            max_length=params["max_length"] + 50,  # buffer for sentence completion
            min_length=params["min_length"],
            num_beams=5,
            no_repeat_ngram_size=3,
            length_penalty=1.0,
            truncation=False,                       # don't cut internally
            early_stopping=False,                   # don't stop mid-sentence
            do_sample=False
        )
        
        return summary[0]['summary_text']

# Singleton instance
summarizer_instance = None

def get_summarizer():
    global summarizer_instance
    if summarizer_instance is None:
        summarizer_instance = Summarizer()
    return summarizer_instance
