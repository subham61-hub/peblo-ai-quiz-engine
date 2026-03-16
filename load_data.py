import json
from app.database import SessionLocal, engine, Base
from app.models import SourceDocument, ContentChunk, QuizQuestion
import uuid

Base.metadata.create_all(bind=engine)

def load_sample_data():
    db = SessionLocal()
    with open("../data/sample_questions.json", "r") as f:
        questions = json.load(f)

    # Create a dummy source
    source_id = "SRC_SAMPLE"
    source = SourceDocument(id=source_id, filename="sample.pdf", grade=1, subject="Mixed", topic="Mixed")
    db.add(source)

    for q in questions:
        # Create chunk
        chunk_id = f"{source_id}_CH_{uuid.uuid4().hex[:8]}"
        chunk = ContentChunk(
            id=chunk_id,
            source_id=source_id,
            text=q["question"],
            grade=q["grade"],
            subject=q["subject"],
            topic=q["topic"]
        )
        db.add(chunk)

        # Create question
        question = QuizQuestion(
            id=str(uuid.uuid4()),
            question=q["question"],
            type=q["type"],
            options=json.dumps(q["options"]),
            answer=q["answer"],
            difficulty=q["difficulty"],
            grade=q["grade"],
            subject=q["subject"],
            topic=q["topic"],
            source_chunk_id=chunk_id
        )
        db.add(question)

    db.commit()
    db.close()
    print("Sample data loaded")

if __name__ == "__main__":
    load_sample_data()