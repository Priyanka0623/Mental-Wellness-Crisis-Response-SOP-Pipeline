from app.evaluation.rubric import PASSING_SCORE
from app.models.schemas import QualityScore


def evaluate_quality(dimensions: dict[str, int]) -> QualityScore:
    total = sum(dimensions.values())
    return QualityScore(
        total=total,
        passing=total >= PASSING_SCORE,
        dimensions=dimensions,
        missing_sections=[],
        recommendations=["A named human approver must approve before operational use."],
    )
