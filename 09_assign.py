
import os
from google import genai

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found!")
    raise SystemExit

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"


# Function to generate unit test cases
def generate_tests():
    print("\n--- UNIT TEST CASE GENERATOR ---")

    print("Enter your Python program.")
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

    prompt = f"""
    You are an expert Python software tester.

    Generate unit test cases for the following Python program.

    Program:
    {code}

    Requirements:
    1. Use Python unittest framework.
    2. Include normal test cases.
    3. Include edge cases.
    4. Include invalid input test cases where applicable.
    5. Provide complete executable test code.
    6. Briefly explain the test cases.
    """

    try:
        print("\nGenerating unit test cases... Please wait.")

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n--- GENERATED UNIT TEST CASES ---")
        print(response.text)

    except Exception as e:
        print("Error:", e)


# Function to detect bugs
def detect_bugs():
    print("\n--- BUG DETECTION ---")

    print("Enter your Python program.")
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

    prompt = f"""
    You are an expert Python code reviewer.

    Analyze the following Python program and detect bugs.

    Program:
    {code}

    Provide the result in these sections:
    1. Bugs and errors found
    2. Explanation of each bug
    3. Possible runtime errors
    4. Corrected Python code
    5. Suggestions to improve the program

    If no bugs are found, clearly mention that.
    """

    try:
        print("\nDetecting bugs... Please wait.")

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        print("\n--- BUG DETECTION REPORT ---")
        print(response.text)

    except Exception as e:
        print("Error:", e)


# Main menu
while True:
    print("\n====================================")
    print(" AI UNIT TEST GENERATOR & BUG DETECTOR")
    print("====================================")
    print("1. Generate Unit Test Cases")
    print("2. Detect Bugs in Python Program")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        generate_tests()

    elif choice == "2":
        detect_bugs()

    elif choice == "3":
        print("Thank you for using the application!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
