🧭 ClearStep AI

Turn confusing messages into clearer next steps.

ClearStep AI is a student-built Streamlit application designed to help users understand confusing letters, notices, instructions and everyday messages.

It organizes pasted text into simple explanations, practical checklists and short summaries.

🎯 Project Objective

To make complicated written information easier to understand by presenting it in a clear and organized format.

✨ Features

* AI-powered explanations: Uses Google’s Gemini API to simplify written information.
* Action checklists: Organizes possible next steps into a checklist.
* Short summaries: Presents the main points in a concise format.
* Demo mode: Provides basic rule-based text extraction and general reminders without an API key.
* Safety reminders: Highlights common concerns involving links, payment requests, verification codes and urgency.
* Downloadable output: Allows users to download generated text.

🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* Google GenAI Python SDK
* Git and GitHub

🤖 AI Integration

The application integrates Google’s Gemini API using the official google-genai Python SDK.

* Model: Gemini 2.5 Flash-Lite
* API key is configured through Streamlit Community Cloud Secrets.
* Eligible free-tier usage depends on Google’s quotas and terms.

API key configuration:

Add the following to Streamlit Community Cloud App Settings → Secrets:

GEMINI_API_KEY = "your-api-key"

Never publish your actual API key in the repository.

🧪 Demo Mode

When no API key is configured, ClearStep AI switches to demo mode.

Demo mode uses basic rules to extract text and display general safety reminders. It does not provide genuine AI-powered interpretation.

🚀 Run Locally

Requirements: Python 3.10+

1. Clone the repository:

git clone https://github.com/Bhanu6767/ClearStep-AI.git
cd ClearStep-AI

2. Install dependencies:

pip install -r requirements.txt

3. Start the application:

streamlit run app.py

🧪 Tests

Run the automated tests:

python -m unittest discover -v

🔒 Safety and Limitations

* Do not paste passwords, OTPs, account numbers, full addresses or sensitive personal information.
* AI-generated output may be incorrect or incomplete.
* Verify important dates, fees and obligations with the original sender or a qualified professional.
* The application does not verify the authenticity of senders or links.

📁 Project Structure

ClearStep-AI/
├── app.py
├── core.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── test_core.py

🎓 Project Information

Created as a student project to practise Python application development, Streamlit and AI integration.

Developer: Bhanu Partap Singh

📄 License

See the LICENSE file for license information.