# Gemini OS & Computer Organization Bot

A command-line AI assistant powered by Google Gemini, specialized in teaching Operating Systems and Computer Architecture concepts.

## Features
- **Expert Knowledge**: Specialized in CPU scheduling, memory management (paging/segmentation), and I/O.
- **Beginner Friendly**: Explains complex Assembly and OS concepts in simple language.
- **Interactive CLI**: Easy-to-use command-line interface.

## Prerequisites
- Python 3.9+
- A Google Gemini API Key

## Setup Instructions

1. **Clone the repository** (or save the script as `main.py`).
2. **Install dependencies**:
   ```bash
   pip install -U google-generativeai python-dotenv

3. Create a .env file in the same directory and add your key:
    ```bash
        GEMINI_API_KEY=your_api_key_here

Source Code (main.py)

    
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

        # Using Gemini 3 Flash for optimized speed and logic
        model = genai.GenerativeModel(
            model_name="gemini-3-flash", 
            system_instruction="""
        You are a command-line AI assistant specialized in:
        - Operating Systems (Kernels, System Calls, Deadlocks)
        - Computer Organization (ALU, Control Unit, Registers)
        - CPU, Memory, I/O (DMA, Interrupts, Cache)
        - Processes, Threads, Scheduling (RR, SJF, Multilevel queues)
        - Paging, Segmentation, Virtual Memory
        - Assembly-level concepts (x86, RISC-V)
        Explain concepts clearly, step-by-step, for beginners.
        Use technical accuracy but simple language.
        """
        )

        print("-" * 50)
        print("Gemini CMD Bot: OS & Computer Organization")
        print("Type 'exit' to quit.")
        print("-" * 50 + "\n")

        while True:
            user_input = input(">> ")

            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye.")
                break

            if not user_input.strip():
                continue

            try:

                response = model.generate_content(user_input)
                print("\n" + response.text + "\n")
                print("-" * 30)

            except Exception as e:
                print(f"Error: {e}")

 _ _ _

Example Questions to Ask
"Explain the difference between a process and a thread using a kitchen analogy."

"How does Paging prevent external fragmentation?"

"What happens during a CPU context switch?"

"Explain the 5-stage RISC pipeline."
