from agents import Agent, Runner
from connection import config

# --- Agent 1: The Helpful Assistant (already created) ---
assistant_agent: Agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant"
)

# --- Agent 2: The Summarizer ---
summarizer_agent: Agent = Agent(
    name="Summarizer",
    instructions="You are an expert summarizer. Your task is to take a piece of text and provide a concise, clear summary of it."
)

# --- Agent 3: The Translator ---
translator_agent: Agent = Agent(
    name="Translator",
    instructions="You are a professional translator. Your sole purpose is to translate English text into French. Do not add any extra commentary, just provide the translation."
)


# --- Running the Agents ---

print("--- Running the Assistant Agent ---")
assistant_result = Runner.run_sync(
    assistant_agent,
    "What is the capital of Pakistan?",
    run_config=config
)
print(f"Assistant Output: {assistant_result.final_output}\n")


print("--- Running the Summarizer Agent ---")
summary_input = """
The Internet, a global network of interconnected computer networks, uses the Internet protocol suite (TCP/IP) to link billions of devices worldwide. It is a network of networks that consists of private, public, academic, business, and government networks of local to global scope, linked by a broad array of electronic, wireless, and optical networking technologies.
"""
summarizer_result = Runner.run_sync(
    summarizer_agent,
    summary_input,
    run_config=config
)
print(f"Summarizer Output: {summarizer_result.final_output}\n")


print("--- Running the Translator Agent ---")
translator_result = Runner.run_sync(
    translator_agent,
    "Hello, how are you? My name is Sultan!",
    run_config=config
)
print(f"Translator Output: {translator_result.final_output}")