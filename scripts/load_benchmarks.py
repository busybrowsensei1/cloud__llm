import json
import os
import sys
from pathlib import Path

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.db import Base, SessionLocal, engine
from app.models import Benchmark

Base.metadata.create_all(bind=engine)

db = SessionLocal()
benchmark_dir = Path(os.getenv("BENCHMARK_DIR", "benchmarks"))
files = sorted(
    file for file in benchmark_dir.glob("*.json") if file.name != "sample.json"
)
inserted = 0
skipped = 0

for file in files:
    with file.open(encoding="utf-8") as handle:
        data = json.load(handle)

    for item in data:
        existing = db.query(Benchmark).filter_by(
            type=item["type"],
            prompt=item["prompt"],
        ).first()
        if existing:
            skipped += 1
            continue

        db.add(
            Benchmark(
                type=item["type"],
                prompt=item["prompt"],
                expected=item.get("expected", ""),
                custom_metadata=item.get("metadata", {}),
                test_cases=item.get("test_cases", []),
            )
        )
        inserted += 1

db.commit()
print(f"Benchmarks loaded successfully. Inserted={inserted}, Skipped={skipped}")
