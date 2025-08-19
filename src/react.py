from .config import client, MODEL
import json
import math

def calculator(expression: str) -> str:
    # Very constrained evaluator: supports + - * / and pow(**)
    allowed = {"__builtins__": {}}
    return str(eval(expression, allowed, {"pow": pow, "sqrt": math.sqrt}))

def reason_and_act():
    tools = [
        {
            "type": "function",
            "function": {
                "name": "calculator",
                "description": "Evaluate a basic math expression and return the result as string.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "Math expression, e.g., '120/1.5'"
                        },
                    },
                    "required": ["expression"],
                },
            },
        }
    ]

    # maintain conversation history manually
    messages = [
        {"role": "user", "content": "What's the average speed if distance=120 km and time=1.5 h? Answer in km/h."}
    ]

    # Step 1: ask model; it may choose to call the calculator
    first = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        temperature=0.2,
    )

    msg = first.choices[0].message

    if msg.tool_calls:
        for call in msg.tool_calls:
            if call.function.name == "calculator":
                args = json.loads(call.function.arguments)
                result = calculator(args["expression"])
                # append tool call result to messages
                messages.append({
                    "role": "assistant",
                    "tool_calls": [call.model_dump()]  # record model’s tool call
                })
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "name": "calculator",
                    "content": result
                })

        # Step 2: get final answer after tool execution
        final = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.2,
        )
        print(final.choices[0].message.content)
    else:
        print(msg.content)


