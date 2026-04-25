"""
tools/github/comment_on_issue.py
Posts a comment on a GitHub issue or pull request.
"""

import os
import httpx


def comment_on_issue(issue_number: int, body: str) -> dict:
    """
    Post a comment on a GitHub issue or pull request.

    Args:
        issue_number: The issue or PR number.
        body: Comment body (Markdown supported).

    Returns:
        GitHub API response dict containing the comment ID and URL.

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

    url = f"https://api.github.com/repos/{repo}/issues/{issue_number}/comments"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    with httpx.Client(timeout=30) as client:
        response = client.post(url, json={"body": body}, headers=headers)
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Comment on a GitHub issue or PR")
    parser.add_argument("--issue", type=int, required=True, help="Issue/PR number")
    parser.add_argument("--body", required=True, help="Comment body")
    args = parser.parse_args()

    result = comment_on_issue(args.issue, args.body)
    print(f"Comment posted: {result['html_url']}")
