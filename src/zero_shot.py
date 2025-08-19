from .config import client, MODEL

def zero_short():
    r = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user",
             "content": "Translate to French (no explanation): 'How are you doing today?'"}
        ],
        temperature=0.2,
    )
    print(r.choices[0].message.content)


