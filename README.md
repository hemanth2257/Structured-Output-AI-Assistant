
# Structured Output AI Assistant

## Project description
A small Python student-service-desk assistant. It routes messages into four categories and returns validated JSON.

## Categories
1. Academic
2. Fees
3. Technical
4. Laboratory

## Features
- Two prompt versions and three few-shot examples (`prompts.py`)
- Structured JSON output
- JSON Schema validation
- 12 regular test messages
- Separate held-out dataset
- Invalid-input and prompt-guardrail handling
- Automated unit tests

## Setup
Recommended: Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
```

## Run the assistant
```bash
python main.py
```
Enter a student message. Type `test` to run the 12-message dataset, or `exit` to quit.

## Run automated tests
```bash
python -m unittest discover -s tests -v
```

## Execution mode
**Offline rule-based simulation.** The project does not call an LLM or any paid API. All simulated responses are generated using Python keyword matching and predefined response templates. They must not be described as actual model-generated responses.

## Files
- `main.py`: routing assistant and interactive command line
- `validator.py`: JSON parsing and schema validation
- `prompts.py`: two prompt versions and few-shot examples
- `test_dataset.json`: 12 normal test cases
- `heldout_dataset.json`: separate evaluation examples
- `invalid_test_cases.json`: invalid input examples
- `tests/test_project.py`: automated tests
- `evaluation_report.md`: evaluation report template

## Known limitations
- Keyword-based matching may not understand synonyms or complex language.
- Some ambiguous messages are rejected instead of guessed.
- Fixed response templates are used; no real LLM inference is performed.
