"""Verification suite ensuring enterprise repository integrity."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_enterprise_subdirectories_present():
    assert (ROOT / "app" / "simulation").exists()
    assert (ROOT / "app" / "hdl").exists()
    assert (ROOT / "app" / "content" / "problem_bank").exists()
    assert (ROOT / "app" / "manuals").exists()
    assert (ROOT / "tests").exists()


def test_problem_bank_counts():
    from app.content.problem_bank.unit1_problems import SOLVED_PROBLEMS as p1
    from app.content.problem_bank.unit2_problems import SOLVED_PROBLEMS as p2
    from app.content.problem_bank.unit3_problems import SOLVED_PROBLEMS as p3
    from app.content.problem_bank.unit4_problems import SOLVED_PROBLEMS as p4
    from app.content.problem_bank.unit5_problems import SOLVED_PROBLEMS as p5

    total = sum(map(len, (p1, p2, p3, p4, p5)))
    assert total >= 16500
