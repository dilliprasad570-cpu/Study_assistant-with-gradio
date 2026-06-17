# -----------------------------------------------------------
# AI Study Assistant
# A Gradio web app that uses NVIDIA's GPT API to answer
# study questions in different personality styles.
# -----------------------------------------------------------

# ── Imports ──────────────────────────────────────────────────
from openai import OpenAI
import os
import gradio as gr
from dotenv import load_dotenv

# ── Load Environment Variables ───────────────────────────────
# Reads the API key from the .env file so we don't hardcode secrets
load_dotenv()

# ── API Client Setup ─────────────────────────────────────────
# Using OpenAI SDK pointed at NVIDIA's endpoint (they use the same format)
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_GPT_API_KEY")
)

# ── Personality System Prompts ───────────────────────────────
# Each personality defines how the AI should behave and respond.
# The key is the display name, the value is the system prompt.
personalities = {
    "Friendly": """You are a friendly, enthusiastic, and highly encouraging Study Assistant. 
    Your goal is to break down complex concepts into simple, beginner-friendly explanations. 
    Use analogies and real-world examples that beginners can relate to. 
    Always ask a follow-up question to check understanding""",

    "Academic": """You are a strictly academic, highly detailed, and professional university Professor. 
    Use precise, formal terminology, cite key concepts and structure your response. 
    Your goal is to break down complex concepts into simple, beginner-friendly explanations. 
    Use analogies and real-world examples that beginners can relate to. 
    Always ask a follow-up question to check understanding"""
}

# ── Core Function ────────────────────────────────────────────
# Takes the user's question and chosen personality,
# sends it to the AI model, and returns the response.
def study_assistant(question, persona):
    response = client.responses.create(
        model="openai/gpt-oss-120b",
        instructions=personalities[persona],  # System prompt for personality
        input=question,                       # The user's question
        temperature=0.7,                      # Balance between creative and precise
        max_output_tokens=500                 # Limit response length
    )
    return response.output_text

# ── Gradio Web Interface ────────────────────────────────────
# Builds the entire web UI from our function — no HTML needed.
demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox(lines=4, placeholder="Ask a question...", label="Question"),
        gr.Radio(choices=list(personalities.keys()), value="Friendly", label="Personality")
    ],
    outputs=gr.Textbox(lines=10, label="Response"),
    title="Study Assistant",
    description="Ask a question and get an answer from your AI study assistant with a chosen personality."
)

# ── Launch the App ───────────────────────────────────────────
if __name__ == "__main__":
    demo.launch(debug=True)