from flask import Flask, render_template, request
from urllib.parse import urlparse
import re
from datetime import datetime

app = Flask(__name__)

SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "banking",
    "confirm", "password", "wallet", "gift", "free", "bonus"
}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "ow.ly", "rb.gy"}

def analyze_url(raw_url):
    """Rule-based educational URL checker. It does not visit the submitted URL."""
    value = raw_url.strip()
    if not value:
        return {"error": "Please enter a website URL."}

    candidate = value if "://" in value else "http://" + value
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    if not host or "." not in host:
        return {"error": "Enter a valid URL, such as https://example.com."}

    score, reasons = 0, []
    if parsed.scheme != "https":
        score += 1
        reasons.append("The URL does not use HTTPS.")
    if "@" in candidate:
        score += 2
        reasons.append("The URL contains an @ symbol, which can hide the real destination.")
    if re.search(r"\d{1,3}(?:\.\d{1,3}){3}", host):
        score += 2
        reasons.append("The hostname uses an IP address instead of a typical domain name.")
    if host in SHORTENERS:
        score += 2
        reasons.append("The domain is a URL-shortening service, so the destination is hidden.")
    if len(host) > 30:
        score += 1
        reasons.append("The domain name is unusually long.")
    if host.count("-") >= 2:
        score += 1
        reasons.append("The domain contains multiple hyphens.")
    if host.count(".") >= 4:
        score += 1
        reasons.append("The hostname contains many subdomains.")
    found_words = sorted(word for word in SUSPICIOUS_WORDS if word in candidate.lower())
    if found_words:
        score += min(2, len(found_words))
        reasons.append("The URL contains attention-grabbing words: " + ", ".join(found_words) + ".")

    if score >= 4:
        status, level = "Potentially suspicious", "high"
        advice = "Do not enter passwords, payment details, or personal information. Verify the website through its official app or a trusted source."
    elif score >= 2:
        status, level = "Needs caution", "medium"
        advice = "Check the domain carefully and confirm that it belongs to the organization you expect."
    else:
        status, level = "No obvious warning signs", "low"
        advice = "This basic check found few warning signs. It cannot guarantee that the website is safe."

    if not reasons:
        reasons.append("No warning signs covered by this basic rule set were detected.")

    return {
        "url": value, "status": status, "level": level, "score": score,
        "reasons": reasons, "advice": advice,
        "checked_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        result = analyze_url(request.form.get("url", ""))
    return render_template("index.html", result=result)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
