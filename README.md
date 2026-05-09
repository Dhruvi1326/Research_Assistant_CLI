# Scientific Research Assistant CLI

A robust Command Line Interface (CLI) tool designed to assist researchers in structured literature review and research planning. This tool leverages Generative AI to decompose complex research questions into actionable sub-questions with reasoning and citations.

## 🚀 Features
- **Structured Analysis:** Uses Gemini 2.5 Flash to provide JSON-formatted research reports.
- **Automated Logging:** Every session is locally archived in `research_log.txt` for audit trails.
- **Secure Configuration:** Implements `.env` management to protect sensitive API credentials.
- **Error Handling:** Robust Unicode and API error management for stable long-term use.

## 🛠️ Technical Stack
- **Language:** Python 3.x
- **AI Engine:** Google GenAI (Gemini 2.5 Flash)
- **Environment:** python-dotenv, JSON, and Local File I/O.

## ⚙️ Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Add your `GEMINI_API_KEY` to a `.env` file.
4. Run: `python main.py`.