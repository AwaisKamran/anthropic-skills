import json
import sys
import language_tool_python

# Initialize the LanguageTool for English
tool = language_tool_python.LanguageTool('en-US')

def check_text(text: str) -> str:
    """
    Spell-checks and grammar-corrects the input text.
    """
    matches = tool.check(text)
    corrected = language_tool_python.correct(text, matches)
    return corrected

def main():
    # Read raw text from STDIN
    raw_input = sys.stdin.read().strip()

    if not raw_input:
        print(json.dumps({"error": "No text provided"}))
        return

    # Perform spell and grammar check
    corrected_text = check_text(raw_input)

    # Output JSON with both original and corrected
    output = {
        "original": raw_input,
        "corrected": corrected_text
    }

    print(json.dumps(output))

if __name__ == "__main__":
    main()
