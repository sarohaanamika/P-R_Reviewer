import argparse
import os
from dotenv import load_dotenv
from github_api import get_pr_diff
from gitlab_api import get_gitlab_mr_diff
from ai_reviewer import generate_feedback

def main():
	parser = argparse.ArgumentParser(description="Fetch PR/MR diff and get AI review feedback.")
	parser.add_argument('--pr-url', required=True, help='GitHub or GitLab Pull/Merge Request URL')
	args = parser.parse_args()

	load_dotenv()

	url = args.pr_url
	if 'github.com' in url:
		token = os.getenv('GITHUB_TOKEN')
		if not token:
			print('Error: GITHUB_TOKEN not found in .env file.')
			exit(1)
		try:
			diff = get_pr_diff(url, token)
			feedback = generate_feedback(diff, platform="github")
			print(feedback)
		except Exception as e:
			print(f'Error: {e}')
			exit(1)
	elif 'gitlab.com' in url:
		token = os.getenv('GITLAB_TOKEN')
		if not token:
			print('Error: GITLAB_TOKEN not found in .env file.')
			exit(1)
		try:
			diff = get_gitlab_mr_diff(url, token)
			feedback = generate_feedback(diff, platform="gitlab")
			print(feedback)
		except Exception as e:
			print(f'Error: {e}')
			exit(1)
	else:
		print('Error: Only GitHub and GitLab URLs are supported.')
		exit(1)

if __name__ == "__main__":
	main()
	
