# Open your terminal.

Set the environment variable.

Bash

export GOOGLE_API_KEY="YOUR_API_KEY_HERE"
Note: Replace YOUR_API_KEY_HERE with your actual Gemini API key. Make sure there are no spaces around the equals sign (=).

Run your script.

Bash

uv run main.py
Permanent Fix (recommended for Linux/macOS)

# Expected Output
The output should look something like this, demonstrating how each agent's instructions shape its response:


(summarizer_agent) sultanmedico@penguin:~/summarizer_agent$ uv run main.py
--- Running the Assistant Agent ---
Assistant Output: The capital of Pakistan is Islamabad.


--- Running the Summarizer Agent ---
Summarizer Output: The Internet is a global network connecting billions of devices through the TCP/IP protocol. It's a network of networks, encompassing private, public, academic, business, and government entities, using diverse technologies to link local to global networks.


--- Running the Translator Agent ---
Translator Output: Bonjour, comment allez-vous ? Je m'appelle Sultan !

(summarizer_agent) sultanmedico@penguin:~/summarizer_agent$ # my-agents-three



A "Summarizer" Agent: This agent will be instructed to take a piece of text and provide a concise summary. This demonstrates how to change an agent's core function.

A "Translator" Agent: This agent will translate text from English to French. This showcases how to give an agent a specific, single-purpose task.

We'll use the same connection.py file you already have, as the underlying API connection remains the same. The changes will all be in main.py.

Step 1: Keep connection.py as it is
You do not need to make any changes to connection.py. The setup for the Gemini API, model, and config is already perfect for what we're about to do.

Step 2: Modify main.py
We will create two new agents in main.py and run them with different inputs to see their distinct outputs.

Here's the new content for your main.py:

