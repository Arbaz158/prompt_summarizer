from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-3.5-turbo-0125"  # 3.5 chat model
# API reference: https://platform.openai.com/docs/api-reference/chat/create
