# TextAI - AI-Powered Text Summarization & Rephrasing

An NLP web app using Google Pegasus and T5 models for intelligent text summarization and rephrasing. Built with FastAPI backend and React frontend. Features adjustable summary lengths, bullet/paragraph formatting, and real-time processing with a clean, responsive UI.

## Features

- **Text Summarization**: Generate concise summaries with three length options (short, medium, long)
- **Smart Rephrasing**: Paraphrase text to improve clarity and readability
- **Flexible Output**: Choose between paragraph or bullet-point formats
- **Real-time Processing**: Fast inference using optimized transformer models
- **Responsive Design**: Clean, modern UI that works across all devices

## Tech Stack

**Backend:**
- FastAPI for REST API development
- Hugging Face Transformers for NLP models
- Google Pegasus Large for summarization
- T5-based model for text rephrasing
- Python 3.10

**Frontend:**
- React with Vite for fast development
- Axios for API communication
- Lucide React for icons
- CSS3 for responsive styling

## Models Used

- **Summarization**: `google/pegasus-large` - Trained specifically for abstractive summarization with consistent output quality
- **Rephrasing**: `humarin/chatgpt_paraphraser_on_T5_base` - Fine-tuned for natural language paraphrasing

## Installation

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m app.main
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

- `POST /api/summarize` - Summarize text with length and format options
- `POST /api/humanize` - Rephrase text for better readability
- `GET /health` - Health check endpoint

## Project Structure

```
text-summarizer-ai/
├── backend/          # FastAPI application
│   ├── app/         # Core application code
│   └── tests/       # API tests
├── frontend/        # React application
│   └── src/        # Components and services
└── docs/           # Documentation
```

## Use Cases

- Academic research paper summarization
- Article and blog post condensation
- Content rephrasing for clarity
- Quick document reviews
- Meeting notes summarization

## Future Improvements

- Multi-language support
- File upload functionality (PDF, DOCX)
- User authentication and history
- Custom model fine-tuning options
- Batch processing capability

## License

MIT License

---

Built as a data science portfolio project demonstrating practical NLP implementation.
