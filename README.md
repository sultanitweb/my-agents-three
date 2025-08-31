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
