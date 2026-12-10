# Math Practice Quiz

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Timed-style arithmetic practice with instant feedback — addition, subtraction and multiplication at three difficulty levels.

## Features

- Three levels: easy (1–10), medium (1–50), hard (1–100)
- Addition, subtraction and multiplication questions
- Instant right/wrong feedback with the correct answer shown
- Score, percentage and an encouraging verdict at the end
- Reproducible question sets with `--seed`

## How to Run

```bash
python3 math_practice_quiz.py
python3 math_practice_quiz.py --questions 10 --level hard
```

## Example Output

```
Math Practice Quiz — medium level (5 questions)
==================================================
6 * 5 = ?      your answer: 30    Correct
9 + 48 = ?     your answer: 58    Wrong (correct answer: 57)
44 + 48 = ?    your answer: 92    Correct
8 * 2 = ?      your answer: 17    Wrong (correct answer: 16)
6 + 14 = ?     your answer: 20    Correct
--------------------------------------------------
Score: 3/5 (60%)
Good job — keep practising the tricky ones.
```

## Author

**Shabd Vyas** — Junior AI Engineer
