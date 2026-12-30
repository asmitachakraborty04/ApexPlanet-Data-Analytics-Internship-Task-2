"""Execute the documented business questions and save their results as CSV."""

from pathlib import Path
import re
import sqlite3

import pandas as pd

from build_database import DATABASE_PATH


SQL_DIR = Path(__file__).resolve().parent
QUERY_PATH = SQL_DIR / "business_questions.sql"
RESULTS_DIR = SQL_DIR / "query_results"


def load_questions(path: Path = QUERY_PATH) -> list[tuple[str, str, str]]:
    """Parse query blocks marked with question_id and question comments."""
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^-- question_id: ", text)[1:]
    questions = []

    for block in blocks:
        lines = block.splitlines()
        question_id = lines[0].strip()
        question_line = next(
            (line for line in lines[1:] if line.startswith("-- question: ")),
            None,
        )
        if question_line is None:
            raise ValueError(f"Missing question description for {question_id}")

        description = question_line.removeprefix("-- question: ").strip()
        query_lines = [
            line
            for line in lines[1:]
            if not line.startswith("-- question_id: ")
            and not line.startswith("-- question: ")
            and not line.startswith("-- Note: ")
        ]
        query = "\n".join(query_lines).strip()
        if not query:
            raise ValueError(f"Missing SQL statement for {question_id}")
        questions.append((question_id, description, query))

    if not questions:
        raise ValueError(f"No question blocks found in {path}")
    return questions


def run_queries() -> None:
    """Execute each query against the generated database and export its result."""
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    questions = load_questions()
    with sqlite3.connect(DATABASE_PATH) as connection:
        for question_id, description, query in questions:
            result = pd.read_sql_query(query, connection)
            output_path = RESULTS_DIR / f"{question_id}.csv"
            result.to_csv(output_path, index=False, encoding="utf-8")
            print(f"\n{question_id}: {description}")
            print(result.to_string(index=False))
            print(f"Saved: {output_path.relative_to(SQL_DIR.parent)}")


if __name__ == "__main__":
    run_queries()
