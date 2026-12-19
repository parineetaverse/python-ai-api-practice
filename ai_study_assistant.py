from google import genai
from getpass import getpass

print("Welcome to AI study assistant")
query = input("Which program topic would u like to learn? ")

api_key = getpass("Enter your API key: ")
client = genai.Client(api_key=api_key)

print("Sending request to Gemini...")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents = query
)
print(response.text)




