# Basic-Streaming-Chatbot-with-Gradio-Groq-and-Ollama
Basic Streaming Chatbot with Gradio for UI, Groq and Ollama as LLMs


🤖 Multi-LLM Chatbot with Gradio (Ollama + Groq)

This project helps learn how to build a streaming AI chatbot using:

Gradio for the frontend
Groq for fast cloud LLM inference
Ollama for running models locally
OpenAI Python SDK for API compatibility

🚀 What This Project Does

This app lets users:

Enter a prompt in a web UI
Choose between local (Ollama) or cloud (Groq) models
See responses stream in real-time (like ChatGPT typing)

🧠 Key Concepts Covered

LLM message structure (system, user)
Streaming responses using generators (yield)
Switching between multiple model providers
Building interactive UIs with Gradio

OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama

🖥️ Run Ollama (Local Model)
Install Ollama
Pull the model used in this project:
ollama pull llama3.2:1b
Start Ollama:
ollama run llama3.2:1b

☁️ Setup Groq (Cloud Model)

In your code, set:

groq_api_key = "your_groq_api_key"
The model used:
llama-3.3-70b-versatile

💬 How the App Works
1. User Input
User enters a message
Selects model: "ollama" or "groq"
2. Routing Logic
def stream_model(prompt, model):
Routes request to the correct backend:
stream_ollama()
stream_groq()

🎛️ UI Components
Textbox → User input
Dropdown → Model selection
Markdown output → Displays formatted response

<img width="1912" height="790" alt="image" src="https://github.com/user-attachments/assets/8d29ae9b-8176-40b4-8352-fd563bb1fb7e" />

🧪 Example Prompts
Explain the AI latency architecture to a layperson → (Ollama)
Explain the AI latency architecture to an aspiring AI engineer → (Groq)

🔄 Switching Between Models
Model	Type	Speed	Use Case
Ollama	Local	Medium,	Offline, privacy
Groq	Cloud	Very Fast,	Production, scale
