import subprocess
from pathlib import Path


def get_repo_status(repo_path: str) -> str:

    path = Path(repo_path)

    if not path.exists() or not path.is_dir():
        return f"Error: Directory does not exist: {repo_path}"

    try:
        result = subprocess.run(
            ["git", "status", "--short"],
            cwd=path,
            capture_output=True,
            text=True,
        )

        if result.returncode == 0:
            output = result.stdout.strip()
            return output if output else "Working tree clean (no uncommitted changes)."

        error_msg = result.stderr.strip() or "Unknown Git error"
        return f"Git Error (code {result.returncode}): {error_msg}"

    except FileNotFoundError:
        return "Error: 'git' executable not found. Ensure Git is installed and in your PATH."
    except Exception as e:
        return f"Unexpected error running git status: {str(e)}"


def get_commit_history(
    repo_path: str,
    limit: int = 10
) -> list[dict[str, str]]:

    path = Path(repo_path)

    if not path.is_dir():
        raise ValueError("Invalid repository path")

    if not 1 <= limit <= 50:
        raise ValueError("Limit must be between 1 and 50")

    result = subprocess.run(
        [
            "git", "log",
            "-n", str(limit),
            "--format=%h%x1f%an%x1f%aI%x1f%s"
        ],
        cwd=path,
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())

    commits = []

    for line in result.stdout.splitlines():
        commit_hash, author, date, message = line.split("\x1f", 3)

        commits.append({
            "hash": commit_hash,
            "author": author,
            "date": date,
            "message": message
        })

    return commits