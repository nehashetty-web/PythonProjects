import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6JeIIz8UFmm3GPsRTTz5TL-jtr990qdMyl5FDruAStueg")


model = genai.GenerativeModel("gemini-2.5-flash")
topic = input("Enter Topic: ")
difficulty = input("Enter Difficulty: ")

prompt = f"""
Act as a technical interviewer.

Generate exactly 5 {difficulty} interview questions on {topic}.

Return ONLY:

Q1. Question
Answer: Answer

Q2. Question
Answer: Answer

No introductions.
No markdown.
No code blocks.
No extra text.
"""

response = model.generate_content(prompt)

print(response.text)