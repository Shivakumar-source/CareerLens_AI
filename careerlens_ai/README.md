# CareerLens AI — You.com Hackathon Project

A beginner-friendly Flask application that researches current career information with the You.com Answer API and displays source citations. It also includes a local demo mode so the interface can be tested before an API key is added.

## Features
- Career profile form: target role, skills, location and experience.
- Live, citation-backed research through You.com Answer API.
- Career overview, common job skills, skill-gap suggestions, project ideas and a 30-day roadmap.
- Clickable source URLs and source excerpts when returned by the API.
- Demo mode when `YDC_API_KEY` is not configured.

## Requirements
- Python 3.10 or later recommended.
- Internet connection for installing packages and calling You.com.
- A You.com API key with access to the Answer API.

## Run on Windows (PowerShell)

1. Extract the ZIP and open the `careerlens_ai` folder in VS Code.
2. Open the VS Code terminal.
3. Create a virtual environment:

   ```powershell
   py -m venv venv
   ```

4. Activate it:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the current terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\\venv\\Scripts\\Activate.ps1
   ```

5. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Copy `.env.example` to `.env`, then replace the value with your own API key:

   ```text
   YDC_API_KEY=your_real_api_key_here
   ```

   Get a key from https://you.com/platform. Keep it private. Do not paste it into HTML or JavaScript and do not upload `.env` to GitHub.

7. Start the application:

   ```powershell
   python app.py
   ```

8. Open http://127.0.0.1:5000 in your browser.

## Test without an API key
You can run the app without creating `.env`. It will show a demo response so you can test the form and page layout. Demo mode does not perform live search and does not provide citations.

## How the You.com integration works
The backend sends a POST request to:

`https://api.you.com/v1/answer`

It sends the API key in the `X-API-Key` header and the research prompt in a JSON `query` field. The response's `answer` is shown in the app. Citation `source` URLs and `excerpts` are displayed separately.

## Suggested hackathon demonstration
1. Enter target role: Data Analyst.
2. Skills: Python, Excel, SQL, HTML, CSS.
3. Location: Bengaluru, India.
4. Experience: Fresher / Student.
5. Click Analyse my career.
6. Explain how the app retrieves current information and displays citations.
7. Open one or two citations to demonstrate source traceability.

## Important limitations and next improvements
- Search results are research leads, not a guarantee that a vacancy is open. Verify each job on the employer's official careers page.
- The first version does not scrape or guarantee a complete list of job vacancies.
- The skill-gap suggestions are advisory. Validate them against the cited job descriptions.
- For the next version, add user accounts, saved reports, resume upload, structured skill extraction, charts, and a comparison of several job descriptions.
- Consider adding a second AI model for structured resume parsing only after the core You.com integration works.

## Project structure

```text
careerlens_ai/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```
