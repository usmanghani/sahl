# Sahl

A Python text-to-speech audio generator using OpenAI's TTS API.

## Description

Sahl is a simple yet powerful tool that converts text to natural-sounding speech using OpenAI's text-to-speech API. It generates high-quality audio files in WAV format with clear, neutral articulation using the 'alloy' voice model.

## Features

- Generate natural-sounding speech from text
- Uses OpenAI's TTS-1 model with the 'alloy' voice
- Outputs audio in WAV format
- Simple, easy-to-use API
- Includes extended sample text for demonstration

## Requirements

- Python >= 3.12
- OpenAI API key
- Dependencies:
  - openai >= 2.14.0

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd sahl
```

2. Install dependencies using uv (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install openai
```

3. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

## Usage

### Basic Usage

Run the script with the sample text:

```bash
python sahl.py
```

This will generate an audio file named `sahl_voice.wav` in the current directory.

### Using as a Module

```python
from sahl import generate_sahl_voice

# Generate audio from custom text
text = "Your custom text goes here."
generate_sahl_voice(text, output_path="output.wav")
```

### Function Parameters

- `text` (str): The text to convert to speech
- `output_path` (str, optional): Path where the audio file will be saved. Defaults to "sahl_voice.wav"

## Sample Output

The included sample text is a contemplative piece about speech and communication that demonstrates the natural flow and clarity of the generated voice.

## API Configuration

The script uses the following OpenAI TTS configuration:
- Model: `tts-1`
- Voice: `alloy`
- Format: `wav`

## Error Handling

The script includes error handling for API failures and will print error messages if audio generation fails.

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]
