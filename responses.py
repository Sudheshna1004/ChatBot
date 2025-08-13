# Loads intent-response map and picks responses; also contains a tiny rule-based entity extractor

import json
import random
import re

with open("intents.json", "r") as f:
    data = json.load(f)

RESPONSES = {intent["tag"]: intent["responses"] for intent in data["intents"]}

def get_response_for_tag(tag):
    responses = RESPONSES.get(tag, RESPONSES.get("unknown"))
    return random.choice(responses)

# Very small entity extractor to pull order IDs like ORD12345 or numeric ids
ORDER_ID_RE = re.compile(r"\b(?:ORD|order|#)?\s*([A-Z]{2,}\d+|\d{4,})\b", re.IGNORECASE)

def extract_entities(text):
    text = text.strip()
    entities = {}
    m = ORDER_ID_RE.search(text)
    if m:
        entities["order_id"] = m.group(1)
    return entities
