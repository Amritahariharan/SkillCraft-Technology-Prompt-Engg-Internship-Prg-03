# Task 03 – Prompting for Task Automation

automation_prompt = """
Convert the following notes into structured JSON with 'Topic', 'KeyPoints', and 'Summary' fields.

Notes:
AI helps automate repetitive tasks.
It improves efficiency and accuracy.
Many industries use AI to analyze data and make decisions.
"""

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": automation_prompt}]
)
print(response.choices[0].message.content)
