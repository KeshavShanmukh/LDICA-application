"""Verify core repository structure and the enterprise problem-bank contents."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_enterprise_subdirectories_present():
    assert (ROOT / "app" / "simulation").is_dir()
    assert (ROOT / "app" / "hdl").is_dir()
    assert (ROOT / "app" / "content" / "problem_bank").is_dir()
    assert (ROOT / "app" / "manuals").is_dir()
    assert (ROOT / "tests").is_dir()


def test_problem_bank_counts():
    from app.content.problem_bank.unit1_problems import SOLVED_PROBLEMS as p1
    from app.content.problem_bank.unit2_problems import SOLVED_PROBLEMS as p2
    from app.content.problem_bank.unit3_problems import SOLVED_PROBLEMS as p3
    from app.content.problem_bank.unit4_problems import SOLVED_PROBLEMS as p4
    from app.content.problem_bank.unit5_problems import SOLVED_PROBLEMS as p5

    counts = [len(problems) for problems in (p1, p2, p3, p4, p5)]
    assert all(count >= 3300 for count in counts)
