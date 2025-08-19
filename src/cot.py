from .config import client, MODEL

def chain_of_thought():
    prompt = (
        "Solve and show brief steps, then give 'Final Answer: <number>'.\n"
        "Question: If a train travels 120 km in 1.5 hours, what is its average speed in km/h?"
    )
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    print(r.choices[0].message.content)


