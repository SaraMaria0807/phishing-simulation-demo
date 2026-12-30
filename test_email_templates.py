from email_templates import TEMPLATES

def test_templates_have_required_fields():
    for t in TEMPLATES:
        for key in ("technique", "subject", "from_address", "body", "why_it_works"):
            assert key in t

def test_no_real_domains_used():
    banned = ["gmail.com", "paypal.com", "microsoft.com", "google.com"]
    for t in TEMPLATES:
        assert not any(b in t["from_address"] for b in banned)