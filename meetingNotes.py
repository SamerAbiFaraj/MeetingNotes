import ollama
import json
import re
from datetime import date

SYSTEM_PROMPT = """
You are a professional meeting notes processor. Given raw meeting notes or a transcript, extract and return a JSON object with exactly this structure:

{
  "summary": "2-3 sentence overview of what was discussed and decided",
  "decisions": ["list of concrete decisions made"],
  "action_items": [
    {"task": "description", "owner": "person name or 'unassigned'", "due": "date mentioned or 'not specified'"}
  ],
  "open_questions": ["questions raised that were not resolved"],
  "attendees": ["names mentioned"]
}

Return only valid JSON. No markdown, no explanation.
"""

def process_notes(raw_notes: str) -> dict:
    response = ollama.chat(
        model="gemma3:4b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": raw_notes}
        ]
    )
    raw = response["message"]["content"].strip()
    # the model should return valid JSON according to our SYSTEM_PROMPT, but sometimes
    # the response can be empty or malformed which leads to a JSONDecodeError. We
    # catch that early to provide better diagnostics and avoid crashing with an
    # unhelpful stack trace.
    if not raw:
        raise ValueError("Model returned an empty response; unable to parse JSON.")

    # normal case: try to parse directly
    try:
        return json.loads(raw)
    except json.JSONDecodeError as first_exc:
        # attempt to clean up common formatting issues (markdown fences, extraneous text)
        def _attempt_cleanup(text: str) -> str:
            # remove ``` fences and any leading/trailing whitespace
            cleaned = re.sub(r"```(?:json)?\s*", "", text)
            cleaned = cleaned.replace("```", "").strip()
            return cleaned

        cleaned = _attempt_cleanup(raw)
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            # try to extract the first JSON object substring
            match = re.search(r"\{[\s\S]*\}", raw)
            if match:
                try:
                    return json.loads(match.group(0))
                except json.JSONDecodeError:
                    pass

        # if we're still here, nothing worked; log everything for debugging
        print("\n*** Invalid JSON received from model output: ***\n")
        print(raw)
        print("\n*** cleaned attempt: ***\n")
        print(cleaned)
        print("\n*** end of model output ***\n")
        # re‑raise the first exception to preserve context
        raise first_exc

def format_output(data: dict) -> str:
    lines = []
    lines.append(f"# Meeting Notes — {date.today()}\n")
    lines.append(f"## Summary\n{data['summary']}\n")

    if data.get("attendees"):
        lines.append("## Attendees\n" + ", ".join(data["attendees"]) + "\n")

    lines.append("## Decisions")
    for d in data.get("decisions", []):
        lines.append(f"- {d}")

    lines.append("\n## Action Items")
    for item in data.get("action_items", []):
        lines.append(f"- [ ] {item['task']} — **{item['owner']}** (due: {item['due']})")

    if data.get("open_questions"):
        lines.append("\n## Open Questions")
        for q in data.get("open_questions", []):
            lines.append(f"- {q}")

    return "\n".join(lines)

if __name__ == "__main__":
    print("Paste your meeting notes. Press Enter twice when done:\n")
    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    
    raw_notes = "\n".join(lines)
    print("\nProcessing...\n")
    
    try:
        result = process_notes(raw_notes)
    except Exception as err:
        print(f"Error processing notes: {err}")
        # exit with non-zero code to signal failure; no file will be written
        import sys
        sys.exit(1)
    
    formatted = format_output(result)
    
    output_file = f"meeting_{date.today()}.md"
    with open(output_file, "w") as f:
        f.write(formatted)
    
    print(formatted)
    print(f"\nSaved to {output_file}")
