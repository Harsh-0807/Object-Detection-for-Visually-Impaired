import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("GEMINI_API_KEY_VERSION")

def generate_description(object_list):
    if not object_list:
        return "I didn't detect any objects."

    prompt = (
        "You are helping a visually impaired person understand their surroundings. "
        "Based on the following detected objects: "
        f"{', '.join(object_list)}, "
        "describe the full scene in simple, clear language. "
        "Mention approximate relative positions (e.g., 'in front of you', 'to the left', 'behind'). "
        "Also describe the possible setting or environment if it’s obvious (e.g., 'you might be in a kitchen or a park')."
        "If you don't know the name of the object, describe it in a way that is easy to understand."
        "Keep description short and concise."
    )

    response = model.generate_content(prompt)
    return response.text.strip()
