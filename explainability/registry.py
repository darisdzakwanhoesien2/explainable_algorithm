from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1] / "ai"

ALGORITHMS = {
    "Question 5 – Optimization Demo": {
        "file": BASE_DIR / "q5.py",
        "description": """
        ### 🔍 What this code does
        - Demonstrates optimization steps
        - Shows convergence behavior
        - Used for explaining iterative algorithms
        """,
        "concepts": [
            "Optimization",
            "Gradient-based methods",
            "Convergence"
        ]
    },

    "Question 6 – Final Algorithm": {
        "file": BASE_DIR / "q6_final.py",
        "description": """
        ### 🧠 What this code does
        - Final implementation of algorithm Q6
        - Focus on explainability and correctness
        """,
        "concepts": [
            "Explainable AI",
            "Algorithm design"
        ]
    }
}