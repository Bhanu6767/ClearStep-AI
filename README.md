# ClearStep AI 🧭

**Turn confusing messages into clearer next steps.**

ClearStep AI is a student-built Streamlit prototype for organizing letters, notices, instructions, and messages. AI mode can produce a plain-language explanation, checklist, or summary. Demo mode is deliberately labelled and only extracts text plus general reminders; it is not an AI model and should not be treated as a reliable interpretation.

## Features
- Three output styles: explanation, checklist, and short summary
- Optional OpenAI API-powered output (API key entered in the app)
- Clearly labelled demo mode without a key
- General reminders about links, codes, payments, and urgency
- Downloadable text output

## Run locally
1. Install Python 3.10+.
2. Download/clone this repository and open its folder.
3. (Recommended) Create and activate a virtual environment.
4. Run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## AI mode
Enter your API key in the app sidebar. The app does not save it to a file. Never commit API keys or paste sensitive personal data into the app. AI mode requires API access and may incur costs.

## Demo mode
With no API key, the app uses simple rules to extract text and show generic reminders. It does not understand the content or verify sender identity.

## Safety & limitations
- Do not paste passwords, OTPs, account numbers, full addresses, or sensitive personal data.
- AI output may be wrong or omit important information. Verify dates, fees, legal obligations, and other critical details with the original sender or a qualified professional.
- This app does not verify sender or link authenticity.
- No accuracy, safety, or placement guarantee is claimed.

## Project structure
```
ClearStep-AI/
├── app.py
├── core.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── tests/
    └── test_core.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## License
MIT.
