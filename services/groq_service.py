"""
groq_service.py
---------------
Groq LLM Integration for Kisan AI Assistant.
Replaces the Gemini integration to bypass quota limits.
Uses Llama-3.3-70b for fast, free inference.

Requires: GROQ_API_KEY in .env
"""

import os
from typing import List, Dict, Any
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # In production (Streamlit Cloud), dotenv is not needed.

from groq import Groq

# ─── Configuration ────────────────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MODEL_NAME = "llama-3.3-70b-versatile"

# If FAISS confidence >= threshold, skip Groq to save API calls
HIGH_CONFIDENCE_THRESHOLD = 0.85

# ─── Client (lazy singleton) ──────────────────────────────────────────────────
_client = None

def _get_client():
    global _client
    if _client is None:
        if not GROQ_API_KEY:
            raise EnvironmentError(
                "GROQ_API_KEY is not set.\n"
                "Add it to your .env file.\n"
                "Get a free key at: https://console.groq.com/keys"
            )
        _client = Groq(api_key=GROQ_API_KEY)
    return _client

# ─── Prompt Builder ───────────────────────────────────────────────────────────

def build_prompt(question: str, retrieved_results: List[Dict[str, Any]], target_language: str = "English") -> str:
    """Build a RAG prompt from the farmer's question and retrieved KCC context."""
    if retrieved_results:
        context_parts = []
        for i, r in enumerate(retrieved_results, start=1):
            context_parts.append(
                f"Reference {i}:\n"
                f"  Q: {r.get('question', '')}\n"
                f"  A: {r.get('answer', '')}"
            )
        context_str = "\n\n".join(context_parts)
    else:
        context_str = "No specific references found in the KCC database."

    base_prompt = (
        f"Context from KCC dataset:\n{context_str}\n\n"
        f"Farmer Question:\n{question}\n\n"
        "You are a concise agricultural assistant helping Indian farmers. "
        "Give a direct, practical answer in 3-4 sentences max. "
        "Use the KCC context above if relevant. If not relevant, answer from knowledge. "
        "Do NOT use markdown formatting, bullet points, or headers. Plain text only."
    )
    
    if target_language.lower() != "english":
        base_prompt += f"\n\nCRITICAL: Respond entirely in {target_language}. Do not use English."
        
    return base_prompt

# ─── Translation ──────────────────────────────────────────────────────────────

def translate_text(text: str, target_language: str) -> str:
    """Translate text to target language via Groq."""
    if not text or target_language.lower() == "english":
        return text
    if not GROQ_API_KEY:
        return text
        
    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": f"You are a professional translator. Translate the given text exactly into {target_language}. Provide ONLY the translation with no other text, conversational filler, or markdown formatting."},
                {"role": "user", "content": text}
            ],
            temperature=0.1,
            max_tokens=1024,
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return text

# ─── Audio Transcription ──────────────────────────────────────────────────────

def transcribe_audio(audio_file_tuple) -> str:
    """
    Transcribe audio via Groq Whisper API. 
    audio_file_tuple should be a tuple like ("audio.wav", bytes) to satisfy httpx.
    """
    if not GROQ_API_KEY:
        return "Error: GROQ_API_KEY not configured."
        
    try:
        client = _get_client()
        transcription = client.audio.transcriptions.create(
            file=audio_file_tuple,
            model="whisper-large-v3",
            response_format="text"
        )
        return transcription
    except Exception as e:
        return f"Error transcribing audio: {str(e)}"

# ─── Main API Call ────────────────────────────────────────────────────────────

def generate_ai_answer(
    question: str,
    retrieved_results: List[Dict[str, Any]],
    force: bool = False,
    target_language: str = "English"
) -> tuple[str, str]:
    """
    Generate AI answer using Groq SDK and Llama3.

    Smart optimization: skips Groq when FAISS confidence >= 0.85
    unless force=True is passed. Returns (detailed_answer, audio_summary).
    """
    if not GROQ_API_KEY:
        return (
            "⚠️ **GROQ_API_KEY not configured.**\n\n"
            "Add it to your `.env` file:\n"
            "`GROQ_API_KEY=your_key_here`\n\n"
            "Get a free key at: [console.groq.com/keys](https://console.groq.com/keys)",
            "API key not configured."
        )

    # Smart skip: if match is highly confident, don't ping API
    if not force and retrieved_results:
        best_score = retrieved_results[0].get("score", 0.0)
        if best_score >= HIGH_CONFIDENCE_THRESHOLD:
            return (
                f"ℹ️ *Groq skipped — strong database match found (score: {best_score:.2f}).*\n\n"
                "The KCC Database Answer above is already highly relevant.\n"
                "Tick **'Ask Groq anyway'** below to force an AI explanation.",
                "High confidence database match displayed."
            )

    prompt = build_prompt(question, retrieved_results, target_language)

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful agricultural AI assistant assisting Indian farmers."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3, # low temp for more factual answers
            max_tokens=512,
        )
        answer = response.choices[0].message.content.strip()
        if not answer:
            return "No answer generated. Please try again.", "No answer generated."
            
        # AI Answer generated successfully
        # Use the same exact answer for the voice-over audio
        audio_summary = answer
            
        return answer, audio_summary

    except Exception as e:
        err = str(e)
        if any(x in err for x in ["429", "rate", "limit"]):
            return (
                "⚠️ **Groq AI quota/rate limit exceeded.**\n\n"
                "Please wait a moment and try again.\n"
                "The **KCC Database Answer** above is still reliable.",
                "Rate limit exceeded."
            )
        return (
            f"⚠️ **Groq AI unavailable.**\n\n"
            f"`{err}`\n\n"
            "The KCC Database Answer above is still available.",
            "AI Service Unavailable."
        )

# ── Self-test ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    test_q = "How to control aphids in mustard crop?"
    test_r = [{"question": test_q, "answer": "Spray neem oil.", "score": 0.72}]
    ans, aud = generate_ai_answer(test_q, test_r, force=True)
    print("Answer:", ans)
    print("Audio:", aud)
