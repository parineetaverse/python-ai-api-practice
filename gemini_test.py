
from google import genai
from getpass import getpass

api_key = getpass("Enter your Gemini API key: ")

client = genai.Client(api_key=api_key)

print("Sending request to Gemini...")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain Python dictionaries to a beginner."
)

print(response.text)
