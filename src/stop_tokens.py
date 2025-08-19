from .config import client, MODEL

def stop_tokens():
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Write a 2-line dialogue: 'Alice:' then 'Bob:'"}],
        temperature=0.2,
        stop=["\nAlice:"],  # stop when the model attempts to start Alice again
    )
    print(r.choices[0].message.content)


