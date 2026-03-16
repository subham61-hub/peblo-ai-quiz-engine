# Peblo AI Backend Engineer Challenge

## Overview
This is a backend system for Peblo's AI-powered learning platform that ingests educational content from PDFs, generates quiz questions using LLMs, and serves adaptive quizzes via APIs.

## Architecture
- **Backend**: FastAPI (Python)
- **Database**: SQLite with SQLAlchemy
- **LLM**: OpenAI GPT-3.5-turbo
- **PDF Processing**: PyPDF2

## Features
1. **Content Ingestion**: Upload PDF files, extract text, chunk into manageable segments.
2. **Quiz Generation**: Use LLM to generate MCQ, True/False, and Fill-in-the-blank questions.
3. **Quiz Retrieval**: API to fetch quizzes based on filters (grade, subject, topic, difficulty).
4. **Answer Submission**: Submit student answers and get correctness feedback.
5. **Adaptive Difficulty**: Simple logic to adjust difficulty based on performance.

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd peblo-backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key: `LLM_API_KEY=your_key_here`
   - Database URL is set to SQLite by default.

4. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Load sample data:
   ```bash
   python load_data.py
   ```

## API Endpoints

### POST /ingest
Upload a PDF file to ingest content.
- **Input**: Multipart file upload
- **Output**: Source ID

### POST /generate-quiz
Generate quiz questions from ingested content.
- **Input**: `{"source_id": "SRC_001"}`
- **Output**: Success message

### GET /quiz
Retrieve quiz questions with optional filters.
- **Query Params**: grade, subject, topic, difficulty
- **Output**: List of questions

### POST /submit-answer
Submit a student answer.
- **Input**: `{"student_id": "S001", "question_id": "Q12", "selected_answer": "3"}`
- **Output**: Correctness and next difficulty

## Demo Video
See the demo video: `YourName_JuniorBackendAIEngineer_Demo.mp4`

## Sample Outputs
- Extracted content chunks stored in DB
- Generated questions in `data/sample_questions.json`
- API responses as per endpoints

## Evaluation
This system demonstrates clean architecture, AI integration, and adaptive logic for the Peblo challenge.