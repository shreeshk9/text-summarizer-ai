from transformers import pipeline
from app.utils import measure_time

class Humanizer:
    def __init__(self):
        # Using better paraphrasing model
        self.model = pipeline("text2text-generation", model="humarin/chatgpt_paraphraser_on_T5_base")
    
    @measure_time
    def humanize(self, text: str) -> str:
        """
        Paraphrase/humanize text to make it sound more natural and conversational
        """
        # Add instruction for more natural output
        input_text = f"Make this easier to understand and more conversational: {text}"
        
        result = self.model(
            input_text,
            max_length=512,
            num_beams=5,
            num_return_sequences=1,
            temperature=1.2,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            repetition_penalty=1.2
        )
        
        return result[0]['generated_text']

# Singleton instance
humanizer_instance = None

def get_humanizer():
    """Get or create humanizer instance"""
    global humanizer_instance
    if humanizer_instance is None:
        humanizer_instance = Humanizer()
    return humanizer_instance
