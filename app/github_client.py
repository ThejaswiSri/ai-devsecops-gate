import httpx
import os
from typing import Dict, Any

class GitHubClient:
    """Handles interactions with the GitHub REST API to post review comments and commit statuses."""

    def __init__(self, token: str = None):
        self.token = token or os.getenv("GITHUB_TOKEN", "")
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }

    def post_pr_comment(self, repo_full_name: str, pr_number: int, comment_body: str) -> Dict[str, Any]:
        """Posts a PR review comment to GitHub."""
        if not self.token:
            print("[!] [GITHUB CLIENT] Warning: No GITHUB_TOKEN provided. Simulating comment post locally.", flush=True)
            return {"status": "simulated", "comment": comment_body}

        url = f"https://api.github.com/repos/{repo_full_name}/issues/{pr_number}/comments"
        payload = {"body": comment_body}

        with httpx.Client() as client:
            response = client.post(url, headers=self.headers, json=payload)
            if response.status_code == 201:
                print(f"[+] [GITHUB CLIENT] Successfully posted review comment to PR #{pr_number}", flush=True)
                return response.json()
            else:
                print(f"[!] [GITHUB CLIENT] Failed to post comment: {response.status_code} - {response.text}", flush=True)
                return {"status": "failed", "code": response.status_code}

    def set_commit_status(self, repo_full_name: str, commit_sha: str, state: str, description: str) -> Dict[str, Any]:
        """Sets a commit status check ('success', 'failure', 'pending', or 'error') on the PR head commit."""
        if not self.token or not commit_sha:
            print(f"[!] [GITHUB CLIENT] Simulating commit status ({state}): {description}", flush=True)
            return {"status": "simulated", "state": state}

        url = f"https://api.github.com/repos/{repo_full_name}/statuses/{commit_sha}"
        payload = {
            "state": state,
            "description": description[:140],
            "context": "AI DevSecOps Gate"
        }

        with httpx.Client() as client:
            response = client.post(url, headers=self.headers, json=payload)
            if response.status_code == 201:
                print(f"[+] [GITHUB CLIENT] Set commit status '{state}' on {commit_sha[:7]}", flush=True)
                return response.json()
            else:
                print(f"[!] [GITHUB CLIENT] Failed to set status: {response.status_code} - {response.text}", flush=True)
                return {"status": "failed", "code": response.status_code}