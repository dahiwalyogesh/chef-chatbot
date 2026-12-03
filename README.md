# 👨‍🍳 Chef Chatbot

A command-line AI chatbot with the personality of a friendly Italian head chef, built with Python and the Claude API.

## Features
- Chats with an AI chef using a system prompt (personality and rules)
- Remembers the conversation, with a limit to control cost
- Removes old messages in pairs so the conversation stays valid
- Handles API errors without crashing
- Keeps the API key safe in a .env file

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Create a `.env` file with: `L1=your-key`
3. Run: `python chef_chatbot.py`

## What I learned
- Calling an LLM API from Python
- System prompts and conversation memory
- Managing token cost with a history limit
- Error handling and keeping secrets safe