from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXCLUDE_DIRS = {
    ".git", "__pycache__", "explainability", ".idea", ".vscode"
}

def discover_projects():
    """
    Discovers top-level folders and Python scripts inside them.
    Returns:
    {
        "ai": [Path("ai/q5.py"), Path("ai/q6_final.py")],
        "mfml": [...],
        ...
    }
    """
    projects = {}

    for item in ROOT.iterdir():
        if item.is_dir() and item.name not in EXCLUDE_DIRS:
            scripts = sorted(
                p for p in item.glob("*.py")
                if not p.name.startswith("_")
            )
            if scripts:
                projects[item.name] = scripts

    return projects