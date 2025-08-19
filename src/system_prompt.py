from .config import client, MODEL

def system_prompt():
    messages = [
        {"role": "system", "content": "You are a terse senior Go instructor. Prefer bullet points and short code."},
        {"role": "user", "content": "Explain interfaces in Go with a tiny example."}
    ]
    r = client.chat.completions.create(model=MODEL, messages=messages, temperature=0.3)
    print(r.choices[0].message.content)


