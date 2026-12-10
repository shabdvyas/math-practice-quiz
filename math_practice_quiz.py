#!/usr/bin/env python3
"""Math Practice Quiz — timed arithmetic practice with instant feedback.

Usage:
    python3 math_practice_quiz.py                     # demo quiz (5 questions)
    python3 math_practice_quiz.py --questions 10 --level hard
    Levels: easy (numbers 1-10), medium (1-50), hard (1-100).
"""

import argparse
import operator
import random

OPS = {"+": operator.add, "-": operator.sub, "*": operator.mul}
LEVELS = {"easy": (1, 10), "medium": (1, 50), "hard": (1, 100)}


def make_question(rng, level="medium"):
    """Generate one arithmetic question. Returns (question_text, answer)."""
    low, high = LEVELS[level]
    op = rng.choice(list(OPS))
    a, b = rng.randint(low, high), rng.randint(low, high)
    if op == "-" and b > a:  # keep answers non-negative for school practice
        a, b = b, a
    if op == "*":  # keep multiplication tables manageable
        a, b = rng.randint(2, 12), rng.randint(2, 12)
    return f"{a} {op} {b} = ?", OPS[op](a, b)


def run_quiz(num_questions=5, level="medium", seed=42):
    """Run a quiz, auto-answering correctly on even questions (demo mode).

    Returns (score, total, results) where results are
    (question, correct_answer, given_answer, was_correct).
    """
    rng = random.Random(seed)
    results, score = [], 0
    for i in range(num_questions):
        question, answer = make_question(rng, level)
        given = answer if i % 2 == 0 else answer + 1  # demo: alternate right/wrong
        is_correct = given == answer
        score += int(is_correct)
        results.append((question, answer, given, is_correct))
    return score, num_questions, results


def verdict(score, total):
    """Encouraging verdict based on the score."""
    pct = score / total * 100 if total else 0
    if pct == 100:
        return "Perfect score! Outstanding work."
    if pct >= 80:
        return "Excellent! Almost there."
    if pct >= 60:
        return "Good job — keep practising the tricky ones."
    if pct >= 40:
        return "Fair start — a little daily practice will help a lot."
    return "Don't give up — practise 10 minutes a day and retry."


def main():
    parser = argparse.ArgumentParser(description="Practise arithmetic.")
    parser.add_argument("--questions", type=int, default=5)
    parser.add_argument("--level", choices=LEVELS, default="medium")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    score, total, results = run_quiz(args.questions, args.level, args.seed)
    print(f"Math Practice Quiz — {args.level} level ({total} questions)")
    print("=" * 50)
    for question, answer, given, ok in results:
        status = "Correct" if ok else f"Wrong (correct answer: {answer})"
        print(f"{question:<14} your answer: {given:<5} {status}")
    print("-" * 50)
    print(f"Score: {score}/{total} ({score / total * 100:.0f}%)")
    print(verdict(score, total))


if __name__ == "__main__":
    main()
