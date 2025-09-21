import re
import requests

def get_pr_diff(pr_url: str, token: str) -> str:
	"""
	Fetches the diff of a GitHub pull request.
	Args:
		pr_url (str): The URL of the pull request.
		token (str): GitHub personal access token.
	Returns:
		str: The diff text of the pull request.
	Raises:
		Exception: If the request fails or the URL is invalid.
	"""
	# Example PR URL: https://github.com/owner/repo/pull/123
	match = re.match(r'https://github.com/([^/]+)/([^/]+)/pull/(\d+)', pr_url)
	if not match:
		raise ValueError('Invalid PR URL format')
	owner, repo, pr_number = match.groups()
	api_url = f'https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}'
	headers = {
		'Authorization': f'token {token}',
		'Accept': 'application/vnd.github.v3.diff'
	}
	response = requests.get(api_url, headers=headers)
	if response.status_code != 200:
		raise Exception(f'GitHub API error: {response.status_code} {response.text}')
	return response.text
