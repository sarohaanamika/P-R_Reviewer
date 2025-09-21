# 🚀 AI-Powered PR Review Agent

A cross-platform Pull Request (PR) and Merge Request (MR) reviewer that uses local open-source LLMs (Ollama + Mistral/Llama3) or cloud AI (OpenAI, Gemini) to generate actionable, professional code review feedback for GitHub and GitLab.

---

## 🌟 Features
- **Supports GitHub & GitLab:** Review PRs/MRs from both platforms with a single tool.
- **AI-Powered Feedback:** Uses LLMs to analyze code diffs for bugs, style, security, and best practices.
- **Web & CLI Interface:** Submit PR/MR URLs via a simple web form or command line.
- **Local & Cloud Models:** Works with local models (Ollama: Mistral, Llama3) or cloud APIs (OpenAI, Gemini).
- **Customizable & Extensible:** Easily switch models or add new providers.

---

## 🛠️ How It Works
1. **Input:** Enter a PR/MR URL (GitHub or GitLab) in the web interface or CLI.
2. **Diff Fetch:** The tool fetches the code diff using platform APIs.
3. **AI Review:** The diff is sent to an LLM (local or cloud) with a prompt to act as a senior code reviewer.
4. **Feedback:** The AI returns structured, actionable feedback—instantly!

---

## 🤖 How CodeMate Helped Build This Project
This project was built from scratch with the continuous help of the **CodeMate AI extension**:
- **Project Planning:** CodeMate helped break down requirements into actionable steps and created a clear roadmap.
- **API Integration:** Guided the implementation of GitHub and GitLab API calls for fetching PR/MR diffs.
- **AI Model Integration:** Provided code and troubleshooting for integrating OpenAI, Gemini, and Ollama (local LLMs).
- **Web & CLI Development:** Generated Flask web app code, HTML templates, and CLI logic for a seamless user experience.
- **Debugging & Troubleshooting:** Diagnosed errors, suggested fixes, and helped switch between cloud and local models as needed.
- **Documentation:** Drafted this very documentation and provided best practices for sharing on LinkedIn and GitHub.

> “With CodeMate’s step-by-step guidance, I was able to focus on design and user experience, while the AI handled boilerplate, API quirks, and rapid prototyping. It felt like having an expert coding partner available 24/7!”

---

## ⚡ Tech Stack
- **Python** (Flask, requests, dotenv)
- **Ollama** (for local LLMs: Mistral, Llama3, etc.)
- **OpenAI / Gemini** (optional, for cloud LLMs)
- **HTML/CSS** (for the web UI)

---

## 🚦 Quick Start

**1. Clone & Install**
```sh
git clone https://github.com/sarohaanamika/P-R_Reviewer.git
cd P-R_Reviewer
python3 -m venv .venv
source .venv/bin/activate
pip install -r pr-reviewer/requirements.txt
```

**2. (Optional) Set up Ollama for local LLMs**
```sh
brew install ollama
ollama serve
ollama run mistral
```

**3. Run the Web App**
```sh
python pr-reviewer/app.py
# Visit http://127.0.0.1:5000/
```

**4. Or use the CLI**
```sh
python pr-reviewer/main.py --pr-url <PR-or-MR-URL>
```

---

## 🔒 Security & Privacy
- All code review happens locally if using Ollama—your code never leaves your machine.
- For cloud models, API keys are loaded from `.env` and never hardcoded.

---

## 💡 Why I Built This
> “I wanted a fast, private, and intelligent way to review code changes across platforms, powered by the latest open-source and cloud AI models. This project is a step toward smarter, more accessible code review for everyone.”

---

## 📣 Let’s Connect!
If you found this project interesting, let’s connect!
🔗 [Your LinkedIn Profile]
💬 DM me for collaboration, feedback, or questions!

---

**Special thanks to the CodeMate extension for being my AI coding partner throughout this journey!**
This is a [Next.js](https://nextjs.org) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app).

## Getting Started

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
# or
bun dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.js`. The page auto-updates as you edit the file.

This project uses [`next/font`](https://nextjs.org/docs/app/building-your-application/optimizing/fonts) to automatically optimize and load [Geist](https://vercel.com/font), a new font family for Vercel.

## Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js) - your feedback and contributions are welcome!

## Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/app/building-your-application/deploying) for more details.
