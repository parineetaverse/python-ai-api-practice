from google import genai
from getpass import getpass

print("Paste your info below. ")
print("Write END on a new line when you finish.")

text_lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    text_lines.append(line)
source_text = "\n".join(text_lines)

while True:
    summary_style = input(
        "Choose Summary style (Short/Detailed/Bullet points): "
    ).strip().lower()

    if summary_style in ["short", "detailed", "bullet points"]:
        print("Summary Style:", summary_style)
        break

    else:
        print("Invalid choice. Please try again.")

length = len(source_text)
print("\n-----INPUT DETAILS-----")
print("Characters: ", length)

        

prompt = f""" You are an expert text summarizer.
Summarize the given information: {source_text} 
original text length : {length} characters.
Summary style: {summary_style}

Instructions:
1.for short summary style aim for approximately one-third of the original text character count.

2.For Detailed summary aim for half of the original character count.

3.For bullet points summary style, present the most important information as clear bullet points.

4.Preserve the original meaning and important facts.

5.Do not introduce the information that is not in the original text. """


api_key = getpass("Enter your API key: ")
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model = "gemini-3.8-flash",
    contents = prompt
)
print("-----GENERATED SUMMARY-----")
print(response.text)