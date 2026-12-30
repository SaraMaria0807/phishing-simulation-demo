from email_templates import TEMPLATES

def show_template(t):
    print(f"\n{'='*60}")
    print(f"Technique: {t['technique']}")
    print(f"From: {t['from_display']} <{t['from_address']}>")
    print(f"Subject: {t['subject']}\n")
    print(t["body"])
    print(f"\n--- Why this works ---\n{t['why_it_works']}")

if __name__ == "__main__":
    for t in TEMPLATES:
        show_template(t)
        input("\n[Press Enter for next example]")