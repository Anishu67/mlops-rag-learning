from openai import OpenAI

client = OpenAI(api_key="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")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Say hello"}]
)

print(response.choices[0].message.content)
