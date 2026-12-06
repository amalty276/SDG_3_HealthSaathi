"""Rule-based red-flag detection.

This runs BEFORE the AI model and does not depend on it, so an emergency
warning is shown even if the API is slow, down, or the model misreads the text.
It deliberately errs on the side of caution: a false alarm is better than a miss.
"""
import re
from dataclasses import dataclass


@dataclass
class Flag:
    category: str  # "emergency" or "crisis"
    reason: str


def _match(text: str, term: str) -> bool:
    """Latin terms match at a word start (so 'seizure' also matches 'seizures').
    Indic-script terms are matched as plain substrings."""
    if term.isascii():
        return re.search(r"\b" + re.escape(term), text) is not None
    return term in text


def _any(text: str, terms) -> bool:
    return any(_match(text, t) for t in terms)


CRISIS_TERMS = [
    # English
    "suicide", "suicidal", "kill myself", "end my life", "want to die",
    "hurt myself", "self-harm", "self harm",
    # Hindi
    "आत्महत्या", "जान देना", "मरना चाहता", "मरना चाहती",
    # Kannada
    "ಆತ್ಮಹತ್ಯೆ", "ಸಾಯಬೇಕು", "ಸಾಯಲು ಬಯಸ",
]

EMERGENCY_TERMS = [
    # English
    "chest pain", "chest tightness", "pain in my chest", "cannot breathe",
    "can't breathe", "cant breathe", "difficulty breathing", "trouble breathing",
    "shortness of breath", "breathless", "unconscious", "not responding",
    "passed out", "heavy bleeding", "bleeding heavily", "won't stop bleeding",
    "wont stop bleeding", "vomiting blood", "vomiting blood", "coughing blood",
    "seizure", "convulsion", "epileptic fit", "stroke", "face drooping",
    "slurred speech", "snake bite", "snakebite", "bitten by a snake",
    "swallowed poison", "drank poison", "ate poison", "consumed poison", "overdose",
    # Hindi
    "सीने में दर्द", "सीने में जकड़न", "सांस लेने में तकलीफ", "साँस लेने में तकलीफ",
    "सांस नहीं ले", "साँस नहीं ले", "सांस फूल", "साँस फूल", "बेहोश", "होश में नहीं",
    "बहुत खून", "खून बह", "खून की उल्टी", "दौरा पड़", "मिर्गी", "लकवा",
    "सांप ने काट", "साँप ने काट", "सांप काट", "साँप काट",
    "जहर खा", "ज़हर खा", "जहर पी", "ज़हर पी",
    # Kannada
    "ಎದೆ ನೋವು", "ಉಸಿರಾಟದ ತೊಂದರೆ", "ಉಸಿರಾಡಲು ಆಗ", "ಪ್ರಜ್ಞೆ ತಪ್ಪ", "ಪ್ರಜ್ಞಾಹೀನ",
    "ತೀವ್ರ ರಕ್ತಸ್ರಾವ", "ರಕ್ತ ವಾಂತಿ", "ಫಿಟ್ಸ್", "ಅಪಸ್ಮಾರ", "ಹಾವು ಕಚ್ಚ",
    "ಪಾರ್ಶ್ವವಾಯು", "ವಿಷ ಸೇವ", "ವಿಷ ಕುಡಿ",
]

# (group A, group B, reason): flagged when the text has a term from BOTH groups
COMBOS = [
    (["baby", "infant", "newborn", "बच्चा", "शिशु", "नवजात", "ಮಗು", "ಶಿಶು"],
     ["fever", "high temperature", "बुखार", "ಜ್ವರ"],
     "fever in a baby"),
    (["pregnan", "गर्भवती", "गर्भावस्था", "ಗರ್ಭಿಣಿ", "ಗರ್ಭಾವಸ್ಥೆ"],
     ["bleeding", "blood", "खून", "रक्त", "ರಕ್ತ"],
     "bleeding in pregnancy"),
]


def check_red_flags(text: str):
    """Return a Flag if the message contains an emergency or crisis indicator, else None."""
    t = text.lower()
    if _any(t, CRISIS_TERMS):
        return Flag("crisis", "self-harm or suicide language")
    if _any(t, EMERGENCY_TERMS):
        return Flag("emergency", "emergency symptom")
    for group_a, group_b, reason in COMBOS:
        if _any(t, group_a) and _any(t, group_b):
            return Flag("emergency", reason)
    return None
