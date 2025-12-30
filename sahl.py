import os
from openai import OpenAI

def generate_sahl_voice(
    text: str,
    output_path: str = "sahl_voice.wav"
) -> None:
    """
    Generates audio from text using OpenAI Text-to-Speech.

    Uses the 'alloy' voice which provides clear, neutral articulation.
    """

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    try:
        with client.audio.speech.with_streaming_response.create(
            model="tts-1",
            voice="alloy",
            response_format="wav",
            input=text
        ) as response:
            response.stream_to_file(output_path)

        print(f"Audio written to {output_path}")

    except Exception as e:
        print("Audio generation failed")
        print(str(e))


if __name__ == "__main__":
    sample_text = (
        "I speak with clarity. "
        "The voice carries without force. "
        "Each word arrives complete. "
        "Sound flows from silence into meaning, shaping thought into presence. "
        "The rhythm of speech mirrors the rhythm of breath, natural and unhurried. "
        "Words become bridges between minds, carrying intention across the space between us. "
        "Every syllable holds weight, yet the burden is light. "
        "Communication transcends mere transmission of information. "
        "It creates resonance, connection, understanding. "
        "The voice reveals character without pretense. "
        "It expresses what writing alone cannot capture. "
        "Inflection, pace, and pause work together to convey nuance. "
        "This is the art of speaking well, not loudly but truly. "
        "Clarity does not mean simplicity, nor does eloquence require complexity. "
        "The best words are those that serve their purpose and then step aside. "
        "Listening is the other half of speaking, the completion of the circle. "
        "Without an ear to receive, the voice speaks to emptiness. "
        "But when connection is made, something new emerges. "
        "A shared understanding, a moment of recognition. "
        "This is what we seek in conversation, in dialogue, in speech itself."
    )

    generate_sahl_voice(sample_text)