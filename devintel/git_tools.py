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