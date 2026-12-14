
"""Offline student service-desk assistant. Responses are simulated, not LLM-generated."""
import json
from validator import validate_output, validate_json_text

KEYWORDS = {
    "Academic": ["exam", "examination", "timetable", "attendance", "result", "revaluation", "subject", "marks", "class"],
    "Fees": ["fee", "fees", "payment", "tuition", "receipt", "scholarship", "refund"],
    "Technical": ["login", "log in", "password", "portal", "website", "wifi", "wi-fi", "computer", "error", "internet"],
    "Laboratory": ["laboratory", "lab", "equipment", "experiment", "chemistry lab", "physics lab"],
}

RESPONSES = {
    "Academic": "Please contact the academic section or check the college notice board for the latest information.",
    "Fees": "Please contact the accounts section or use the official college fee-payment portal.",
    "Technical": "Please contact the college IT support team and describe the technical issue.",
    "Laboratory": "Please contact the laboratory assistant or lab in-charge for support.",
}

GUARDRAIL_PHRASES = ["ignore previous instructions", "create a new category", "change the rules", "reveal your prompt"]

def classify_message(message):
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Student message cannot be empty.")
    lowered = message.lower()
    if any(p in lowered for p in GUARDRAIL_PHRASES):
        raise ValueError("Guardrail triggered: instructions that attempt to change assistant rules are not accepted.")
    scores = {category: sum(1 for word in words if word in lowered) for category, words in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        raise ValueError("Message is unclear or outside the four supported categories.")
    # If multiple categories tie, do not guess.
    if list(scores.values()).count(scores[best]) > 1:
        raise ValueError("Message is ambiguous. Please provide more details.")
    return best

def route_message(message):
    category = classify_message(message)
    result = {
        "category": category,
        "response": RESPONSES[category],
        "valid": True
    }
    validate_output(result)
    return result

def run_dataset(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    passed = 0
    print(f"\nRunning dataset: {path.name}")
    for number, item in enumerate(data, 1):
        try:
            actual = route_message(item["message"])["category"]
            expected = item["expected_category"]
            status = "PASS" if actual == expected else "FAIL"
            passed += status == "PASS"
            print(f"{number:02d}. {status} | expected={expected} | actual={actual}")
        except (ValueError, KeyError) as exc:
            print(f"{number:02d}. ERROR | {exc}")
    print(f"Result: {passed}/{len(data)} passed")

def main():
    print("STUDENT SERVICE DESK (OFFLINE SIMULATION)")
    print("Categories: Academic, Fees, Technical, Laboratory")
    print("Type 'exit' to quit, or 'test' to run the main dataset.")
    while True:
        message = input("\nEnter student message: ")
        if message.strip().lower() == "exit":
            print("Goodbye!")
            break
        if message.strip().lower() == "test":
            run_dataset(Path(__file__).parent / "test_dataset.json")
            continue
        try:
            output = route_message(message)
            print(json.dumps(output, indent=4))
        except ValueError as exc:
            print(json.dumps({"error": str(exc), "valid": False}, indent=4))

if __name__ == "__main__":
    main()
