import os
import re
import requests


BASE_URL = "https://api.github.com"


def github_get(owner: str, repo: str, endpoint: str = "",
               params: dict | None = None):

    if not re.fullmatch(r"[a-zA-Z0-9-]+", owner):
        raise ValueError("Invalid GitHub owner")

    if not re.fullmatch(r"[a-zA-Z0-9_.-]+", repo) or repo in (".", ".."):
        raise ValueError("Invalid repository name")

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2026-03-10"
    }

    token = os.getenv("GITHUB_TOKEN")

    if token:
        headers["Authorization"] = f"Bearer {token}"

    response = requests.get(
        f"{BASE_URL}/repos/{owner}/{repo}{endpoint}",
        headers=headers,
        params=params,
        timeout=15,
        allow_redirects=False
    )

    if not response.ok or response.is_redirect:
        raise RuntimeError(
            f"GitHub API error: HTTP {response.status_code}"
        )

    return response.json()


def get_github_repo(owner: str, repo: str) -> dict:
    """Retrieve metadata about a GitHub repository."""

    data = github_get(owner, repo)

    return {
        "name": data["full_name"],
        "description": data["description"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "open_issues": data["open_issues_count"],
        "language": data["language"],
        "default_branch": data["default_branch"],
        "last_updated": data["updated_at"],
        "url": data["html_url"]
    }


def get_github_commits(
    owner: str,
    repo: str,
    limit: int = 10
) -> list[dict]:

    """Retrieve recent commits from a GitHub repository."""

    if not 1 <= limit <= 50:
        raise ValueError("Limit must be between 1 and 50")

    data = github_get(
        owner,
        repo,
        endpoint="/commits",
        params={"per_page": limit}
    )

    commits = []

    for item in data:
        commit = item["commit"]
        author = commit.get("author") or {}

        commits.append({
            "hash": item["sha"],
            "author": author.get("name"),
            "date": author.get("date"),
            "message": commit["message"],
            "url": item["html_url"]
        })

    return commits