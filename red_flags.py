"""
Simple rule-based red flag checker.

The machine learning model learned from English job postings of 2012-2014, so it can miss
newer scam styles (for example a "registration fee" asked on WhatsApp). These rules look for
well-known warning signs of job scams and work together with the model.
"""
import re

# (short title, explanation for the user, regular expression)
RULES = [
    ("Asks you to pay money",
     "A real employer never takes a registration, security, training or joining fee from a candidate.",
     r"(registration|security|joining|training|processing|application|refundable|kit)\W+(\w+\W+){0,2}(fee|fees|deposit|charge|charges|amount)"),
    ("Contact only on WhatsApp/Telegram",
     "Genuine companies use official e-mail addresses or their careers page, not chat apps.",
     r"\b(whatsapp|telegram)\b"),
    ("Asks for personal or bank details early",
     "Aadhaar, PAN, bank or card details should never be shared before you are actually hired.",
     r"(aadhaar|aadhar|pan card|bank (account )?(details|number)|account number|passport copy|\botp\b|\bcvv\b|atm pin)"),
    ("Promises easy money or a guaranteed job",
     "Offers like 'no interview needed' or 'guaranteed job' are typical for scams.",
     r"(no\s+(experience|interview|skills?|qualification)s?(\s+(or|and)\s+\w+)?\s+(is\s+|are\s+)?(needed|required|necessary)|without\s+(an\s+)?interview|guarantee[d]?\s+(job|income|salary|placement|selection))"),
    ("Uses a free e-mail address",
     "Companies normally write from their own domain, not from Gmail, Yahoo or similar.",
     r"(@|\b)(gmail|yahoo|hotmail|rediffmail)(\.com|\b)"),
    ("Pressure to apply immediately",
     "Scammers create urgency so that you do not have time to check.",
     r"(urgent(ly)?\s+hiring|limited\s+(seats|slots|positions|vacancies)|(seats|slots|positions|vacancies)\s+are\s+limited|apply\s+(now|today|immediately)|hurry\s+up)"),
]
COMPILED = [(title, why, re.compile(pattern, re.IGNORECASE)) for title, why, pattern in RULES]


def find_red_flags(text):
    """Return a list of (title, explanation) for every rule that matches the text."""
    return [(title, why) for title, why, regex in COMPILED if regex.search(text)]
