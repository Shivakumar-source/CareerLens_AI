import os
from flask import Flask, render_template, request, jsonify
import requests
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

YOU_ANSWER_URL = "https://api.you.com/v1/answer"

def demo_response(role, skills, location, experience):
    """Local demonstration when no API key is configured."""
    answer = (
        f"Demo mode: Your target role is {role} in {location or 'your preferred location'}. "
        f"You listed these skills: {skills}. For an entry-level candidate with "
        f"{experience or 'unspecified'} experience, compare your skills with current "
        "job descriptions before applying. Common preparation areas may include "
        "role-specific projects, problem solving, communication, and interview practice. "
        "Connect a You.com API key to retrieve current job-market information and verified citations."
    )
    return {
        "answer": answer,
        "citations": [],
        "demo": True
    }

def get_you_answer(query):
    api_key = os.getenv("YDC_API_KEY", "").strip()
    if not api_key:
        return None

    response = requests.post(
        YOU_ANSWER_URL,
        headers={
            "X-API-Key": api_key,
            "Content-Type": "application/json"
        },
        json={"query": query},
        timeout=45
    )
    response.raise_for_status()
    data = response.json()

    citations = []
    for item in data.get("citations") or []:
        if isinstance(item, dict):
            citations.append({
                "source": item.get("source", ""),
                "excerpts": item.get("excerpts") or []
            })

    return {
        "answer": data.get("answer", "No answer was returned. Please try again."),
        "citations": citations,
        "demo": False
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    payload = request.get_json(silent=True) or {}
    role = (payload.get("role") or "").strip()
    skills = (payload.get("skills") or "").strip()
    location = (payload.get("location") or "").strip()
    experience = (payload.get("experience") or "").strip()

    if not role or not skills:
        return jsonify({"error": "Please enter your target role and current skills."}), 400

    query = f"""
    I am a job seeker targeting the role: {role}.
    My current skills are: {skills}.
    Preferred location: {location or 'India or remote'}.
    Experience level: {experience or 'Fresher / entry-level'}.

    Research current job-market information using recent web sources. Provide:
    1. A short overview of this role and current hiring trends.
    2. Typical skills and qualifications requested in current job postings.
    3. A skill-gap comparison: skills I already listed versus skills I may need to learn.
    4. Three practical projects I can build to demonstrate these skills.
    5. A beginner-friendly 30-day learning roadmap.
    6. Search suggestions or links to relevant current job listings and learning resources.

    Clearly distinguish verified facts from general advice. Do not invent specific vacancies,
    salaries, hiring status, or deadlines. Include source-backed citations wherever available.
    """

    try:
        result = get_you_answer(query)
        if result is None:
            result = demo_response(role, skills, location, experience)
        return jsonify(result)
    except requests.exceptions.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else 502
        message = "You.com rejected the request. Check that your API key is valid and has Answer API access."
        if status == 429:
            message = "The API rate limit or available credits may have been reached. Check your You.com dashboard."
        return jsonify({"error": message}), 502
    except requests.exceptions.Timeout:
        return jsonify({"error": "The search request timed out. Please try again."}), 504
    except requests.exceptions.RequestException:
        return jsonify({"error": "Could not connect to You.com. Check your internet connection and try again."}), 502
    except Exception:
        app.logger.exception("Unexpected error while analysing career profile")
        return jsonify({"error": "Something went wrong. Please try again."}), 500

if __name__ == "__main__":
    app.run(debug=True)
