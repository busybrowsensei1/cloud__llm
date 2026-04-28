from sqlalchemy import JSON, Column, Float, Integer, String, Text, UniqueConstraint

from app.db import Base


class Benchmark(Base):
    __tablename__ = "benchmarks"

    id = Column(Integer, primary_key=True)
    type = Column(String, nullable=False)
    prompt = Column(Text, nullable=False)
    expected = Column(Text, default="")
    custom_metadata = Column(JSON, default={})
    test_cases = Column(JSON, default=[])


class Result(Base):
    __tablename__ = "results"
    __table_args__ = (
        UniqueConstraint("provider", "model_name", "benchmark_id", name="uq_result_cache"),
    )

    id = Column(Integer, primary_key=True)
    provider = Column(String, nullable=False, default="custom")
    model_name = Column(String, nullable=False)
    benchmark_id = Column(Integer, nullable=False)
    prompt = Column(Text, default="")
    expected = Column(Text, default="")
    response = Column(Text, default="")
    score = Column(Float, default=0.0)
    scoring_method = Column(String, default="unknown")
    score_details = Column(JSON, default={})
