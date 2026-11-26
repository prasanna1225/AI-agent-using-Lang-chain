# AI Agent with LangChain and Gemini

I've started learning how to build AI systems. This project is a simple one, but I learned something new today, and I'm documenting it here so I (and anyone else just starting out) can follow along.

This repo shows how I made my first LangChain program talk to Google's Gemini model.

## What It Does

It sends a prompt to a Gemini model through LangChain and prints the model's reply.

## Tech Stack

- Python
- LangChain
- Google Gemini (`gemini-3-flash-preview`)
- PyCharm (any IDE works)

## Setup

### 1. Install the Packages

In your IDE terminal (with your virtual environment active):

```bash
pip install langchain
pip install langchain-google-genai
```

### 2. Get a Gemini API Key

- Go to [Google AI Studio](https://aistudio.google.com/).
- Click **Get API Key** and create a key. It's free to start.

## Example Output

**Prompt:**

```text
Hi, how are you doing?
```

**Response:**

<img width="1326" height="247" alt="image" src="https://github.com/user-attachments/assets/213c7033-ffb5-47e8-820e-6de4a3a85076" />
