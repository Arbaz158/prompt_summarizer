from .config import client, MODEL

def few_shots():
    examples = [
        {"role": "user", "content": "Classify sentiment: 'I love this phone!'"},
        {"role": "assistant", "content": "Positive"},
        {"role": "user", "content": "Classify sentiment: 'This is the worst update ever.'"},
        {"role": "assistant", "content": "Negative"},
    ]
    task = {"role": "user", "content": "Classify sentiment: 'Meh, it's fine I guess.'"}

    r = client.chat.completions.create(
        model=MODEL,
        messages=examples + [task],
        temperature=0.2,
    )
    print(r.choices[0].message.content)  # Expect "Neutral" (or similar)


