from openai import OpenAI


# revoked already
client = OpenAI(
    api_key="sk-proj-xxxxxxxx"
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain what is coding"}
    ]
)

print(completion.choices[0].message)
