from .config import client, MODEL

def call_temp(temp: float):
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "Give 3 spaceship names (comma-separated)."}],
        temperature=temp,  # 0.0 -> deterministic; higher -> more diverse
    )
    return r.choices[0].message.content

def get_temp():
    print("temp=0.1:", call_temp(0.1))
    print("temp=0.8:", call_temp(0.8))


