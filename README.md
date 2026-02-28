# Local Meeting Notes Processor

A small Python utility that leverages an LLM via the [Ollama](https://ollama.ai) API to turn raw meeting notes or transcripts into a structured Markdown summary. The output includes a concise summary, attendee list, decisions, action items, and open questions.

---

## 🔍 Project Overview

- **Source**: `meetingNotes.py`
- **Goal**: Accept free‑form text from the user, send it to an LLM with a system prompt, and parse the returned JSON into a nicely formatted Markdown file.
- **Model**: The script currently uses the `gemma3:4b` Ollama model; you can change this if you prefer another one supported by your Ollama installation.
- **Prompt**: A fixed `SYSTEM_PROMPT` defines the exact JSON schema the model should follow.

## ⚙️ Prerequisites

- Python 3.11+ (tested with 3.13 on Windows)
- The [Ollama CLI & Python package](https://ollama.ai/docs) installed and configured on your system
  - Make sure `ollama` is available from the same environment that runs `meetingNotes.py`.
- Internet access or a local Ollama model depending on your setup.

## 🛠 Installation

1. **Clone or download** this repository into a workspace (for example `C:\LearningPath\LearnLocalModel-Chroma\Local-MeetingNotes`).
2. Open a terminal and navigate to the project directory:
   ```powershell
   cd C:\LearningPath\LearnLocalModel-Chroma\Local-MeetingNotes
   ```
3. (Optional) Create a virtual environment and activate it:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   pip install ollama
   ```

## 🚀 Usage

Run the script from the command line:

```powershell
python meetingNotes.py
```

1. **Paste your meeting notes** or transcript when prompted. Press `Enter` twice to finish.
2. The script will display `Processing...` and then either show the formatted output or an error message.
3. A Markdown file named `meeting_YYYY-MM-DD.md` will be written to the current directory containing the structured meeting notes.

### 📝 Example interaction

```
Paste your meeting notes. Press Enter twice when done:

...
Processing...

# Meeting Notes — 2026-02-28

## Summary
The meeting focused on ...

## Attendees
Mike, Sarah, Jen, tom

... (rest of document)

Saved to meeting_2026-02-28.md
```

Errors such as invalid JSON from the model are handled gracefully with diagnostic output.

## 🔄 Customization

- **Change the model**: edit the `model=` parameter in `process_notes()`.
- **Adjust the prompt**: modify the `SYSTEM_PROMPT` constant to tailor the JSON schema or instructions.
- **Further parsing**: the code includes logic to clean markdown fences, so you can extend it for other edge cases if needed.

## 🧪 Troubleshooting

- If you receive a message like `Model returned an empty response`, ensure that your `raw_notes` string is non‑empty and your model is running correctly.
- Debug output prints the raw and cleaned LLM response when JSON parsing fails – use that to refine your prompt.

## 📄 License

This project is released under the MIT License. Feel free to copy, modify, and distribute.

---

Happy note‑taking! 📝
