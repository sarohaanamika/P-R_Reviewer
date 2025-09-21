from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
from github_api import get_pr_diff
from gitlab_api import get_gitlab_mr_diff
from ai_reviewer import generate_feedback

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', feedback=None)

@app.route('/review', methods=['POST'])
def review():
    pr_url = request.form.get('pr_url', '').strip()
    load_dotenv()
    feedback = None
    error = None
    if not pr_url:
        error = 'Please enter a PR or MR URL.'
    else:
        try:
            if 'github.com' in pr_url:
                token = os.getenv('GITHUB_TOKEN')
                if not token:
                    error = 'GITHUB_TOKEN not found in .env file.'
                else:
                    diff = get_pr_diff(pr_url, token)
                    feedback = generate_feedback(diff, platform="github")
            elif 'gitlab.com' in pr_url:
                token = os.getenv('GITLAB_TOKEN')
                if not token:
                    error = 'GITLAB_TOKEN not found in .env file.'
                else:
                    diff = get_gitlab_mr_diff(pr_url, token)
                    feedback = generate_feedback(diff, platform="gitlab")
            else:
                error = 'Only GitHub and GitLab URLs are supported.'
        except Exception as e:
            error = f'Error: {e}'
    return render_template('index.html', feedback=feedback, error=error, pr_url=pr_url)

if __name__ == '__main__':
    app.run(debug=True)
