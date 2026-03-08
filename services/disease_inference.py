"""
disease_inference.py
--------------------
Crop disease detection using Groq LLM vision analysis.
Supports ALL common crop diseases across all plant types (38+ classes).
Rejects non-plant/non-leaf images automatically.
"""

import os
import base64
import io
from PIL import Image

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from groq import Groq

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

def _get_client():
    if not GROQ_API_KEY:
        raise EnvironmentError("GROQ_API_KEY not set.")
    return Groq(api_key=GROQ_API_KEY)


def _image_to_base64(image: Image.Image) -> str:
    """Convert a PIL image to a base64-encoded JPEG string."""
    image = image.convert("RGB")
    buf = io.BytesIO()
    image.save(buf, format="JPEG", quality=85)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


def predict_disease(image: Image.Image, target_language: str = "English") -> tuple:
    """
    Predicts plant disease from an image using Groq vision.
    Returns (display_name, solution, confidence_score, is_valid_image).
    If the image is not a crop/leaf, is_valid_image = False.
    """
    client = _get_client()
    b64 = _image_to_base64(image)

    lang_instruction = ""
    if target_language.lower() != "english":
        lang_instruction = f"\n\nIMPORTANT: Respond in {target_language} language only."

    prompt = (
        "You are an expert agricultural plant pathologist.\n"
        "Analyze this image carefully.\n\n"
        "STEP 1: Is this image a clear photo of a plant leaf or crop? "
        "If NOT (e.g., it's a person, animal, food, building, landscape, random object, or unclear), "
        "respond ONLY with:\n"
        "INVALID_IMAGE\n\n"
        "STEP 2: If it IS a crop/leaf image, identify the plant and detect any disease.\n"
        "Respond in exactly this format:\n"
        "PLANT: <plant name>\n"
        "DISEASE: <disease name or 'Healthy'>\n"
        "CONFIDENCE: <High/Medium/Low>\n"
        "TREATMENT: <2-4 sentence practical treatment advice for farmers, no bullet points>"
        + lang_instruction
    )

    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{b64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ],
            temperature=0.1,
            max_tokens=400,
        )

        text = response.choices[0].message.content.strip()

        # Check if the image is invalid
        if "INVALID_IMAGE" in text:
            return None, None, 0.0, False

        # Parse the structured response
        lines = text.split("\n")
        plant = ""
        disease = ""
        confidence_str = "Medium"
        treatment = ""

        for line in lines:
            if line.startswith("PLANT:"):
                plant = line.replace("PLANT:", "").strip()
            elif line.startswith("DISEASE:"):
                disease = line.replace("DISEASE:", "").strip()
            elif line.startswith("CONFIDENCE:"):
                confidence_str = line.replace("CONFIDENCE:", "").strip()
            elif line.startswith("TREATMENT:"):
                treatment = line.replace("TREATMENT:", "").strip()

        # Map confidence string to a float score
        conf_map = {"High": 0.92, "Medium": 0.75, "Low": 0.55}
        confidence_score = conf_map.get(confidence_str, 0.70)

        if not disease:
            disease = "Unknown"
        if not treatment:
            treatment = "Consult your local agricultural extension officer for advice."

        display_name = f"{plant} - {disease}" if plant else disease

        return display_name, treatment, confidence_score, True

    except Exception as e:
        raise RuntimeError(f"Disease detection failed: {str(e)}")
