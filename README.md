# Phishing Simulation Demo

An educational, **local-only** demonstration of common phishing techniques: how attackers craft manipulative emails, and how a credential-harvesting login page technically works. Built to understand attacker tactics from the defender's side, as part of learning about social engineering and security awareness.

⚠️ **This project is for education only.**
- It runs entirely on `localhost` and sends nothing anywhere.
- All email addresses, companies, and domains are fictional (`.example.com` / `.example.net`), never real brands or people.
- The mock login page does not store real passwords — see "Design choices" below.
- This must never be used against real people without explicit, written authorization from an organization's leadership and legal/HR teams. Real simulated phishing campaigns (e.g. tools like GoPhish) are run only under formal consent, which is part of why they're effective as training.

## What it includes

1. **`email_templates.py`** — a set of fictional phishing email examples, each labeled with the psychological technique it uses (urgency, authority impersonation, curiosity, etc.) and an explanation of why it works.
2. **`demo.py`** — a command-line walkthrough that displays each email example one at a time with its explanation.
3. **`app.py`** — a local Flask app that mimics a fake login page, to demonstrate the mechanics of a credential-harvesting page: a form that POSTs data to a server the attacker controls.
4. **`test_email_templates.py`** — automated tests that check the email data is well-formed and that no real company domains are used.

## Techniques demonstrated

| Technique | Example |
|---|---|
| Urgency + fear of loss | Fake "account suspension" email with a short deadline |
| Authority impersonation | Fake "CEO" requesting an unusual favor in secrecy |
| Curiosity + false context | Fake "delivery exception" notice for a package |
[Add rows here if you added more templates]

## How to recognize these in real life

- **Urgency or short deadlines** pressuring you to act before you think.
- **Requests to keep something secret** from a coworker or manager.
- **Sender domains that look almost right** but don't quite match the real company (e.g. `company-portal-verify.example.com` instead of the real domain).
- **Unexpected requests** for passwords, gift cards, or payment details, even from someone who looks like an authority figure.
- **Generic greetings** instead of your actual name.
- Always verify suspicious requests through a separate, trusted channel (call the person directly, go to the website yourself instead of clicking the link).

## Running it

```
git clone https://github.com/SaraMaria0807/phishing-simulation-demo.git
cd phishing-simulation-demo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install flask pytest
```

**View the email examples:**
```
python demo.py
```

**Run the local mock login page (localhost only):**
```
python app.py
```
Then visit `http://127.0.0.1:5000` in your browser. Enter any fake test values — do not enter a real password. Submitted data is logged locally to `captured_demo_data.log`. Press Ctrl+C in the terminal to stop the server.

**Run the tests:**
```
python -m pytest -v
```

## Design choices

- **No real credentials are ever stored.** The mock login page intentionally logs the password as `[REDACTED-DEMO]` rather than the actual value, even though it's just a local file on your own machine. The point is to demonstrate the mechanism of credential harvesting, not to build something that stores plaintext passwords.
- **Fictional domains only.** All templates use `.example.com` / `.example.net`, which are reserved domains that can never belong to a real organization, so nothing here could be mistaken for a real company.
- **Runs on localhost only.** `app.py` is never deployed publicly, and includes no code for sending real email.
- **Tests enforce the safety rules**, checking that no real company domain ever appears in the template data.

## Limitations

- This is a small, illustrative set of examples, not an exhaustive list of phishing techniques.
- Real phishing attacks are often far more convincing, personalized (spear phishing), and technically sophisticated than these examples.
- This does not cover technical delivery methods real attackers use, such as domain spoofing or compromised legitimate accounts.
- This is a learning project, not a production security awareness tool. Real organizational phishing simulations use authorized platforms and require legal/HR sign-off.

## What I learned

- How social engineering techniques (urgency, authority, curiosity) are used to bypass critical thinking
- How a basic credential-harvesting page works technically, and why that makes the underlying mechanism easy for attackers to replicate
- Why real security awareness testing requires strict authorization and ethical guardrails
- Building a small Flask app and testing data-driven Python code with pytest

## License

MIT License