import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

# Configure Gemini
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction="""
You are a command-line AI assistant specialized in:
- Operating Systems
- Computer Organization
- CPU, Memory, I/O
- Processes, Threads, Scheduling
- Paging, Segmentation
- Assembly-level concepts
Explain concepts clearly, step-by-step, for beginners.
Use technical accuracy but simple language.
"""
)

print("Gemini CMD Bot (OS & Computer Organization)")
print("Type 'exit' to quit.\n")

while True:
    user_input = input(">> ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye.")
        break

    try:
        response = model.generate_content(user_input)
        print("\n" + response.text + "\n")

    except Exception as e:
        print(f"Error: {e}")
