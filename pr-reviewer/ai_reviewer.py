import ollama

def generate_feedback(diff_text: str, platform: str = "github") -> str:
    """
    Analyze a code diff using the Gemini (Google Generative AI) API and return structured feedback.
    Args:
        diff_text (str): The code diff to review.
        platform (str): The code hosting platform (default: "github").
    Returns:
        str: The AI-generated feedback.
    """
    prompt = f"""
You are a senior software engineer reviewing a pull request. Please analyze the following code diff thoroughly. Look for:
- Any bugs, logical errors, or potential regressions.
- Code style inconsistencies (e.g., PEP 8 violations for Python).
- Security vulnerabilities or performance issues.
- Suggestions for improving readability and maintainability.
Please provide a structured summary of your findings and a final overall assessment.

Here is the diff to review:
{diff_text}
"""
    try:
        response = ollama.chat(
            model='mistral',
            messages=[
                {"role": "system", "content": "You are a helpful and expert code reviewer."},
                {"role": "user", "content": prompt}
            ]
        )
        return response['message']['content'].strip()
    except Exception as e:
        return f"Error generating feedback: {e}"
