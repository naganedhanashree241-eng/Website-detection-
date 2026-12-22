CyberShield – Phishing Website Detection System
A beginner-friendly defensive cybersecurity project built with Python Flask, HTML and CSS.
Features
Accepts a URL from the user.
Checks common phishing indicators (non-HTTPS, URL shorteners, IP-address hosts, unusually long domains, multiple hyphens/subdomains and suspicious words).
Displays a risk indication and explains the rules that triggered.
Does not open, crawl or send requests to the submitted URL.
Requirements
Python 3.9 or newer
pip
Run on Windows
Extract the ZIP file.
Open the extracted CyberShield_Phishing_Detector folder.
Open Command Prompt in this folder.
Create a virtual environment (recommended):
py -m venv venv
venv\Scripts\activate
Install dependencies:
py -m pip install -r requirements.txt
Start the application:
py app.py
Open http://127.0.0.1:5000 in your browser.
Example test inputs
https://example.com
http://secure-account-verify.example.com/login
https://bit.ly/example
Use only harmless example URLs or links you are authorized to inspect.
Important limitations
This is a rule-based educational prototype, not a production phishing detector. It does not query threat-intelligence databases and can produce false positives or false negatives. A low-risk result does not certify a site as safe. Do not enter real passwords or payment information into unknown websites.
Suggested project submission contents
Project title: CyberShield – Phishing Website Detection System
Domain: Cybersecurity / Web Security
Objective: Identify common phishing URL warning signs and improve user awareness.
Modules: URL input, URL parsing, rule-based risk analysis, result display, safety recommendations.
Future enhancements: threat-intelligence API integration, tested machine-learning model, consent-based scan history, browser extension.
Before uploading to Honeywell Edge
Check the portal's project requirements (accepted file type, size limit, required report/demo/video, and whether it expects a ZIP, Git repository, or hosted URL). Upload the ZIP only if ZIP submissions are accepted.
