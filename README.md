# Dice Roller — Collaborative Git Workflow & Quality Gate

A Python/Tkinter Dice Roller desktop application built to demonstrate a controlled, collaborative Git workflow with automated CI quality gates using **GitHub Actions** and **branch rulesets**.

## Project Structure

```text
dice-roller/
├── assets/                     # Dice face (dice_1(1).png – dice_6(4).png) and rotation images
├── dice_logic.py               # Pure dice rolling & animation timing logic (tested in CI)
├── app.py                      # Tkinter GUI application
├── tests/
│   └── test_dice_logic.py      # Automated pytest unit tests
├── requirements.txt            # Python dependencies (pillow, pytest, ruff)
├── .github/
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml              # Automated CI Quality Gate workflow
└── README.md
```

## Environment Requirements

* **Python:** 3.11+ (CI runs on Python 3.11)
* **Packages:** `pillow`, `pytest`, `ruff` (listed in `requirements.txt`)
* **GUI:** `tkinter` (built into Python on Windows/macOS; on Linux install `python3-tk`)

## Local Setup & Run

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

## Local Quality Gate Checks

Run these three commands locally before opening or updating a Pull Request:

| Check | Command | Pass Condition |
| :--- | :--- | :--- |
| **Build / Syntax Check** | `python -m py_compile app.py dice_logic.py` | No syntax or compilation errors |
| **Lint / Static Analysis** | `ruff check .` | No style, formatting, or import errors |
| **Automated Unit Tests** | `python -m pytest -v` | All unit tests pass |

*(To auto-fix simple formatting/import issues flagged by Ruff, run `ruff check --fix .`.)*

## Git Workflow & Branching Rules

* **Protected branch:** `main` — direct pushes, force pushes, and deletions are blocked via a GitHub Branch Ruleset (`protect-main`).
* **Working branches:**
  * `feature/<short-description>` for new functionality or documentation (e.g., `feature/add-docs-and-template`)
  * `fix/<short-description>` for bug fixes or quality-gate demos (e.g., `fix/quality-gate-demo`)
* **Commit messages:** Short, clear, imperative summaries (e.g., `Add pull request template checklist`, `Fix roll_die upper bound`). At least 2 small commits per PR.
* **Pull Requests:** Every change enters `main` through a Pull Request using `.github/pull_request_template.md`, describing **what changed**, **how it was tested**, and **any risks**.

## Automated CI Quality Gate

The workflow in `.github/workflows/ci.yml` runs automatically on every `pull_request` targeting `main`. The required status check **`quality-gate`** executes:

1. **Build / Syntax check:** `python -m py_compile app.py dice_logic.py`
2. **Lint / Static analysis:** `ruff check .`
3. **Automated unit tests:** `python -m pytest -v`

### Merge Blocking Rule

* Merging into `main` is **blocked** if the `quality-gate` status check fails or has not completed.
* **Known limitation (solo repository):** Because this is an individual project, GitHub does not allow self-approval on PRs. Required approving reviews are set to `0` so PRs can be merged once CI passes, while PR-only merging and required CI checks remain strictly enforced.

## Security Notes

* No API keys, tokens, passwords, or secrets are stored in this repository or workflow files.
* Local virtual environments (`.venv/`), IDE configs (`.idea/`), and Python cache directories are excluded via `.gitignore`.