"""Core demo-mode helpers for ClearStep AI. No Streamlit dependency."""
import re


def split_sentences(raw: str):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", raw.strip()) if s.strip()]


def safety_reminders(raw: str):
    text = raw.lower()
    reminders = []
    checks = [
        (r"\b(deadline|due date)\b", "Check any deadline or date against the original sender."),
        (r"\b(payment|pay|fee|invoice|bank transfer)\b", "Verify payment details through an official channel before paying."),
        (r"\b(urgent|immediately|right now|act now)\b", "Urgency can be a pressure tactic. Verify the message independently."),
        (r"\b(password|passcode)\b", "Never share your password or passcode in response to a message."),
        (r"\b(otp|one[- ]time code|verification code)\b", "Never share a one-time or verification code with anyone."),
        (r"\b(click|link|url)\b", "Avoid unfamiliar links; open the official site or app directly."),
        (r"\b(bank|account)\b", "Contact your bank using a contact method from its official website or card."),
    ]
    for pattern, advice in checks:
        if re.search(pattern, text):
            reminders.append(advice)
    return list(dict.fromkeys(reminders))


def demo_explanation(raw: str, style: str):
    sentences = split_sentences(raw)
    reminders = safety_reminders(raw)
    if style == "Short summary":
        body = " ".join(sentences[:3]) or "No readable sentences were detected."
        result = "**Quick extract (demo mode—not an AI summary):**\n\n" + body
    elif style == "Checklist of next steps":
        result = ("**General checklist (demo mode):**\n\n"
                  "- Identify what the message asks you to do.\n"
                  "- Confirm the sender using an official contact method.\n"
                  "- Check any dates, fees, or documents with the original source.\n"
                  "- Do not act on unfamiliar links or share sensitive codes.")
    else:
        body = " ".join(sentences[:5]) or "No readable sentences were detected."
        result = ("**Text extract (demo mode—not an AI interpretation):**\n\n" + body +
                  "\n\nDemo mode only extracts text. It does not reliably interpret context or explain meaning.")
    if reminders:
        result += "\n\n**Safety reminders:**\n\n" + "\n".join(f"- {r}" for r in reminders)
    return result
