import re
import requests
import urllib.parse

def get_gitlab_mr_diff(mr_url: str, token: str) -> str:
	match = re.match(r'https://gitlab.com/([^/]+/[^/]+)/-/merge_requests/(\d+)', mr_url)
	if not match:
		raise ValueError('Invalid GitLab MR URL format')
	project_path, mr_iid = match.groups()
	project_id = urllib.parse.quote(project_path, safe='')
	api_url = f'https://gitlab.com/api/v4/projects/{project_id}/merge_requests/{mr_iid}/changes'
	headers = {'PRIVATE-TOKEN': f'{token}'}
	response = requests.get(api_url, headers=headers)
	response.raise_for_status()
	data = response.json()
	changes = data.get('changes', [])
	diffs = [change.get('diff', '') for change in changes]
	return '\n'.join(diffs)
