
import os
from google import genai

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found!")
    print("Please set GEMINI_API_KEY in your terminal.")
    raise SystemExit

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"

# Function to generate source code
def generate_code():
    print("\n--- SOURCE CODE GENERATOR ---")

    language = input("Enter programming language: ")
    requirement = input("Enter your program requirement: ")

    prompt = f"""
    You are an expert programmer.

    Generate complete and correct source code
    according to the following requirement.

    Programming Language: {language}
    Requirement: {requirement}

    Explain the code briefly after generating it.
    """

    try:
        print("\nGenerating source code... Please wait.")

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n--- GENERATED SOURCE CODE ---")
        print(response.text)

    except Exception as e:
        print("Error:", e)

# Function to review existing source code
def review_code():
    print("\n--- CODE REVIEWER ---")
    print("Paste your source code below.")
    print("Type END on a new line when finished.\n")

    code_lines = []

    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        code_lines.append(line)

    code = "\n".join(code_lines)

    if not code.strip():
        print("No code entered!")
        return

    language = input("Enter programming language: ")

    prompt = f"""
    You are an expert software code reviewer.

    Review the following source code.

    Programming Language: {language}

    Source Code:
    {code}

    Provide the review in these sections:
    1. Errors and bugs
    2. Code quality
    3. Security issues, if any
    4. Suggestions for improvement
    5. Corrected or improved code

    If there are no errors, mention that clearly.
    """

    try:
        print("\nReviewing code... Please wait.")

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n--- CODE REVIEW REPORT ---")
        print(response.text)

    except Exception as e:
        print("Error:", e)

# Main menu
while True:
    print("\n===================================")
    print(" AI SOURCE CODE GENERATOR & REVIEWER")
    print("===================================")
    print("1. Generate Source Code")
    print("2. Review Existing Code")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        generate_code()

    elif choice == "2":
        review_code()

    elif choice == "3":
        print("Thank you for using the application!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")