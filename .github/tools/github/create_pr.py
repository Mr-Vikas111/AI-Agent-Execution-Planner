"""
tools/github/create_pr.py
Creates a GitHub pull request via the GitHub REST API.
"""

import os
import httpx


def create_pull_request(
    title: str,
    body: str,
    head: str,
    base: str = "main",
    draft: bool = False,
) -> dict:
    """
    Create a GitHub pull request.

    Args:
        title: PR title.
        body: PR description (Markdown supported).
        head: Source branch name.
        base: Target branch name (default: main).
        draft: Whether to open as a draft PR.

    Returns:
        GitHub API response dict containing PR number and URL.

    Raises:
        ValueError: If required environment variables are missing.
        httpx.HTTPStatusError: On API error.
    """
    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")

    if not token or not repo:
        raise ValueError(
            "GITHUB_TOKEN and GITHUB_REPOSITORY environment variables must be set."
        )

    url = f"https://api.github.com/repos/{repo}/pulls"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    payload = {
        "title": title,
        "body": body,
        "head": head,
        "base": base,
        "draft": draft,
    }

    with httpx.Client(timeout=30) as client:
        response = client.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Create a GitHub pull request")
    parser.add_argument("--title", required=True)
    parser.add_argument("--body", default="")
    parser.add_argument("--head", required=True)
    parser.add_argument("--base", default="main")
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()

    result = create_pull_request(args.title, args.body, args.head, args.base, args.draft)
    print(f"PR #{result['number']} created: {result['html_url']}")
