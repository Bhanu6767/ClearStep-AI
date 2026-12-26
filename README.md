
# ClearStep AI 🧭

Turn confusing messages into clearer next steps.

ClearStep AI is a student-built Streamlit application that helps organize letters, notices, instructions, and messages into understandable output.

## Features

- Gemini AI-powered plain-language explanations.
- Checklists of practical next steps.
- Short summaries.
- Demo mode when no API key is configured.
- General safety reminders about links, codes, payments, and urgency.
- Downloadable text output.

## AI integration

ClearStep AI uses Google's Gemini API through the official
`google-genai` Python SDK.

The application uses the Gemini 2.5 Flash-Lite model.
Eligible free-tier usage is subject to Google's quotas and terms.

Configure the API key through Streamlit Community Cloud
App Settings → Secrets:

GEMINI_API_KEY = "your-api-key"

Never commit API keys to GitHub.

## Demo mode

Without a configured API key, the application uses
simple rules to extract text and show general reminders.
Demo mode is not a genuine AI interpretation.

## Run locally

Install Python 3.10+.

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Tests

python -m unittest discover -v

## Safety and limitations

- Do not paste passwords, OTPs, account numbers,
  full addresses, or sensitive personal data.
- AI output may be wrong or incomplete.
- Verify dates, fees, and important obligations
  with the original sender or a qualified professional.
- The application does not verify sender or link authenticity.

## Project structure

ClearStep-AI/
├── app.py
├── core.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── test_core.py

## License

See LICENSE.
