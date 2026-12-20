from google import genai
from getpass import getpass

topic = input("Which Quiz topic do u want? -> ")
difficulty_level = input("Level of difficulty? -> ")
number_of_ques = int(input("Number of questions required? -> "))

print("\n ------QUIZ DETAILS------")
print("Topic:", topic)
print("Difficulty Level: ", difficulty_level)
print("Number of Questions: ", number_of_ques)

prompt = f"""
You are an expert quiz creator.

Create a quiz with the following details:

Topic: {topic}
Difficulty: {difficulty_level}
Number of questions: {number_of_ques}

Instructions:
1. Generate exactly the requested number of questions.
2. Include four multiple-choice options for each question.
3. Make sure only one option is correct.
4. Provide the answer key separately at the end.
5. Keep the questions appropriate for the requested difficulty.
"""

print("\n--- Prompt Sent to AI ---")

api_key = getpass("Enter API key: ")
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model = "gemini-3.8-flash",
    contents = prompt
)
print("\n------Your Generated Quiz------")
print(response.text)