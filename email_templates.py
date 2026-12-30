TEMPLATES = [
    {
        "id": "urgency_account",
        "technique": "Urgency + fear of loss",
        "subject": "Action required: Your account will be suspended",
        "from_display": "IT Support",
        "from_address": "it-support@company-portal.example.com",
        "body": (
            "Your account access will be suspended in 2 hours due to a security "
            "policy update. Click here to verify your identity and avoid interruption:\n"
            "http://company-portal-verify.example.com/login\n\n"
            "IT Support Team"
        ),
        "why_it_works": (
            "Creates a short deadline so the victim acts before thinking it through, "
            "and frames the link as avoiding a loss rather than gaining something."
        ),
    },
    {
        "id": "authority_ceo",
        "technique": "Authority impersonation",
        "subject": "Quick favor",
        "from_display": "CEO (Jordan Smith)",
        "from_address": "jordan.smith@company-exec.example.net",
        "body": (
            "Hi, I'm in back-to-back meetings. Can you buy 5 gift cards for a client "
            "appreciation gift and send me the codes? I'll reimburse you. Please keep "
            "this between us for now, it's a surprise.\n\nThanks, Jordan"
        ),
        "why_it_works": (
            "Impersonates someone with authority, creates secrecy to prevent the victim "
            "from checking with a coworker, and requests something unusual but low-friction (gift cards)."
        ),
    },
    {
        "id": "curiosity_delivery",
        "technique": "Curiosity + false context",
        "subject": "Delivery exception for your package",
        "from_display": "Shipping Notifications",
        "from_address": "tracking@example-shipping.example.com",
        "body": (
            "We attempted delivery of your package but encountered an address issue. "
            "View the details and reschedule delivery here: http://example-shipping.example.com/track\n\n"
            "Reference: 48213-X"
        ),
        "why_it_works": (
            "Many people are expecting a package, so this creates plausible curiosity "
            "even without a specific prior order, and a fake reference number adds false legitimacy."
        ),
    },
]