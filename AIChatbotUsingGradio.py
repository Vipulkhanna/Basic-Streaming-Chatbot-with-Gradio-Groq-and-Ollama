import os

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

openai = OpenAI()

openai_api_key = os.getenv("OPENAI_API_KEY")
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
google_api_key = os.getenv("GOOGLE_API_KEY")
groq_url = "https://api.groq.com/openai/v1"
groq_api_key=""
groq = OpenAI(api_key=groq_api_key, base_url=groq_url)


ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
ollama_api_key = os.getenv("OLLAMA_API_KEY", "ollama")
ollama = OpenAI(base_url=ollama_base_url, api_key=ollama_api_key)


system_message = "You are a helpful assistant"


def message_gpt(prompt):
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": prompt},
    ]
    try:
        response = ollama.chat.completions.create(model="llama3.2:1b", messages=messages)
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling Ollama at {ollama_base_url}: {e}"


#def shout(text):
  #  print(f"Shout has been called with input {text}")
 #   return text.upper()


#shout("hello")

def stream_model(prompt, model):
    if model=="ollama":
        result = stream_ollama(prompt)
    elif model=="groq":
        result = stream_groq(prompt)
    else:
        raise ValueError("Unknown model")
    yield from result

def stream_ollama(prompt):
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": prompt}
      ]
    stream = ollama.chat.completions.create(
        model='llama3.2:1b',
        messages=messages,
        stream=True
    )
    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_groq(prompt):
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": prompt}
      ]
    stream = groq.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=messages,
        stream=True
    )
    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result


message_input = gr.Textbox(label="Your message:", info="Enter a message for the LLM", lines=7)
model_selector = gr.Dropdown(["ollama", "groq"], label="Select model", value="ollama")
message_output = gr.Markdown(label="Response:")

view = gr.Interface(
    fn=stream_model,
    title="LLMs", 
    inputs=[message_input, model_selector], 
    outputs=[message_output], 
    examples=[
            ["Explain the AI latency architecture to a layperson", "ollama"],
            ["Explain the AI latency architecture to an aspiring AI engineer", "groq"]
        ], 
    flagging_mode="never"
    )
view.launch()




