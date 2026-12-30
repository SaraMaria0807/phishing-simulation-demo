from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)
LOG_FILE = "captured_demo_data.log"

LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Company Portal Login (DEMO - NOT REAL)</title></head>
<body style="font-family: sans-serif; max-width: 400px; margin: 60px auto;">
  <h2>⚠️ DEMO ONLY: This is a simulated phishing page</h2>
  <p>Nothing you enter here is sent anywhere except your own local log file.</p>
  <form method="POST" action="/submit">
    <label>Username: <input name="username"></label><br><br>
    <label>Password: <input name="password" type="password"></label><br><br>
    <button type="submit">Log In</button>
  </form>
</body>
</html>
"""

@app.route("/")
def login():
    return render_template_string(LOGIN_PAGE)

@app.route("/submit", methods=["POST"])
def submit():
    # Educational note: this is exactly what a real phishing page does —
    # it just writes submitted form data somewhere the attacker controls.
    username = request.form.get("username", "")
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now().isoformat()} | username={username} | password=[REDACTED-DEMO]\n")
    return "<p>This was a demo. Never enter real credentials on an unexpected login page.</p>"

if __name__ == "__main__":
    app.run(debug=True, port=5000)