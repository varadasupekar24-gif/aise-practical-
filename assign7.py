
from google import genai
import os

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("AI Software Documentation Generator")
print("------------------------------------")

print("1. Generate SRS")
print("2. Generate User Stories")
print("3. Generate Software Documentation")

choice = input("Enter your choice (1-3): ")

project = input("Enter your project description: ")

if choice == "1":
    task = """Generate a Software Requirements
    Specification (SRS). Include introduction,
    functional requirements, non-functional
    requirements, and system requirements."""

elif choice == "2":
    task = """Generate user stories in the format:
    As a user, I want to..., so that...."""

elif choice == "3":
    task = """Generate clear software documentation
    explaining the project, its features,
    and its working."""

else:
    print("Invalid choice!")
    exit()

try:
    print("\nGenerating your document...\n")

    response = client.models.generate_content_stream(
        model="gemini-3.8-flash",
        contents=task + "\nProject description: " + project
    )

    print("Generated Output:\n")

    for chunk in response:
        if chunk.text:
            print(chunk.text, end="", flush=True)

    print("\n\nGeneration completed!")

except Exception as e:
    print("Error:", e)
