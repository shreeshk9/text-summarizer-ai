import time
from functools import wraps

def measure_time(func):
    """Decorator to measure function execution time"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return result, end - start
    return wrapper

def get_word_count(text: str) -> int:
    """Count words in text"""
    return len(text.split())

def format_as_bullets(text: str) -> str:
    """Convert paragraph to bullet points"""
    sentences = text.split('. ')
    bullets = '\n'.join([f"• {s.strip()}." if not s.endswith('.') else f"• {s.strip()}" for s in sentences if s.strip()])
    return bullets

def calculate_summary_length(text_length: int, length_type: str) -> dict:
    """Calculate max_length and min_length for summarization based on input"""
    # Better ranges for comprehensive summaries with key points
    if length_type == "short":
        ratio = 0.30  # 30% of original - concise but complete
        max_len = max(80, min(150, int(text_length * ratio)))
        min_len = max(50, int(max_len * 0.65))
    elif length_type == "medium":
        ratio = 0.50  # 50% of original - balanced detail
        max_len = max(150, min(300, int(text_length * ratio)))
        min_len = max(100, int(max_len * 0.65))
    else:  # long
        ratio = 0.70  # 70% of original - comprehensive coverage
        max_len = max(250, min(500, int(text_length * ratio)))
        min_len = max(180, int(max_len * 0.65))
    
    return {"max_length": max_len, "min_length": min_len}