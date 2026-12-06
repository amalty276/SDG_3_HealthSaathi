"""All user-facing text in English, Hindi and Kannada.
Please have a native speaker proofread the Hindi and Kannada strings before a public demo."""

LANGS = {"en": "English", "hi": "हिन्दी", "kn": "ಕನ್ನಡ"}

# Language names handed to the AI model
LANG_NAMES = {
    "en": "English",
    "hi": "Hindi (हिन्दी, written in Devanagari script)",
    "kn": "Kannada (ಕನ್ನಡ, written in Kannada script)",
}

UI = {
    "en": {
        "title": "HealthSaathi",
        "tagline": "Simple, trusted health guidance in your language",
        "placeholder": "Type your health question here...",
        "try_asking": "Try asking",
        "samples": [
            "What should I do for mild dehydration?",
            "How do I treat a minor burn?",
            "What are the danger signs in pregnancy?",
        ],
        "emergency": "⚠️ This could be an emergency. Please go to the nearest hospital now or call 112.",
        "crisis": ("You matter, and you do not have to face this alone. Please talk to someone you trust right now. "
                   "For immediate help call 112, or contact the Tele-MANAS helpline at 14416."),
        "disclaimer": ("This app gives health awareness information only. It is not a substitute for a doctor. "
                       "If you are worried, please see a health worker or doctor."),
        "disclaimer_short": "Awareness information only, not medical advice.",
        "sources": "Sources used",
        "relevance": "match",
        "thinking": "Looking up trusted health information...",
        "no_info": ("I do not have reliable information on this in my health notes. "
                    "Please visit your nearest health centre or speak to a doctor or ASHA worker."),
        "error": "Sorry, something went wrong while getting the answer. Please try again in a moment.",
        "no_key": "No API key found. Add GEMINI_API_KEY to your .env file (see README).",
        "privacy": "No conversation is saved.",
        "clear": "Clear chat",
        "language": "Language / भाषा / ಭಾಷೆ",
    },
    "hi": {
        "title": "हेल्थसाथी",
        "tagline": "आपकी भाषा में सरल और भरोसेमंद स्वास्थ्य जानकारी",
        "placeholder": "अपना स्वास्थ्य संबंधी सवाल यहाँ लिखें...",
        "try_asking": "ये पूछकर देखें",
        "samples": [
            "हल्के डिहाइड्रेशन में क्या करें?",
            "हल्के जलने पर क्या करना चाहिए?",
            "गर्भावस्था में खतरे के संकेत क्या हैं?",
        ],
        "emergency": "⚠️ यह आपातकालीन स्थिति हो सकती है। कृपया तुरंत नज़दीकी अस्पताल जाएँ या 112 पर कॉल करें।",
        "crisis": ("आप जो महसूस कर रहे हैं, वह बहुत मायने रखता है, और आप अकेले नहीं हैं। कृपया अभी किसी भरोसेमंद व्यक्ति से बात करें। "
                   "तुरंत मदद के लिए 112 पर कॉल करें, या Tele-MANAS हेल्पलाइन 14416 पर संपर्क करें।"),
        "disclaimer": ("यह ऐप केवल स्वास्थ्य जागरूकता के लिए है। यह डॉक्टर की सलाह का विकल्प नहीं है। "
                       "किसी भी चिंता में स्वास्थ्य कर्मी या डॉक्टर से मिलें।"),
        "disclaimer_short": "केवल जागरूकता के लिए जानकारी, चिकित्सा सलाह नहीं।",
        "sources": "उपयोग किए गए स्रोत",
        "relevance": "मिलान",
        "thinking": "भरोसेमंद स्वास्थ्य जानकारी खोजी जा रही है...",
        "no_info": ("मेरे स्वास्थ्य नोट्स में इस बारे में भरोसेमंद जानकारी नहीं है। "
                    "कृपया नज़दीकी स्वास्थ्य केंद्र जाएँ या डॉक्टर या आशा कार्यकर्ता से बात करें।"),
        "error": "क्षमा करें, उत्तर लाते समय कुछ गड़बड़ हो गई। कृपया थोड़ी देर बाद फिर कोशिश करें।",
        "no_key": "API कुंजी नहीं मिली। अपनी .env फ़ाइल में GEMINI_API_KEY जोड़ें (README देखें)।",
        "privacy": "कोई बातचीत सहेजी नहीं जाती।",
        "clear": "चैट साफ़ करें",
        "language": "Language / भाषा / ಭಾಷೆ",
    },
    "kn": {
        "title": "ಹೆಲ್ತ್‌ಸಾಥಿ",
        "tagline": "ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಸರಳ ಮತ್ತು ವಿಶ್ವಾಸಾರ್ಹ ಆರೋಗ್ಯ ಮಾರ್ಗದರ್ಶನ",
        "placeholder": "ನಿಮ್ಮ ಆರೋಗ್ಯ ಪ್ರಶ್ನೆಯನ್ನು ಇಲ್ಲಿ ಬರೆಯಿರಿ...",
        "try_asking": "ಇವುಗಳನ್ನು ಕೇಳಿ ನೋಡಿ",
        "samples": [
            "ಸ್ವಲ್ಪ ನಿರ್ಜಲೀಕರಣವಾದರೆ ಏನು ಮಾಡಬೇಕು?",
            "ಸ್ವಲ್ಪ ಸುಟ್ಟರೆ ಏನು ಮಾಡಬೇಕು?",
            "ಗರ್ಭಾವಸ್ಥೆಯಲ್ಲಿ ಅಪಾಯದ ಲಕ್ಷಣಗಳು ಯಾವುವು?",
        ],
        "emergency": "⚠️ ಇದು ತುರ್ತು ಪರಿಸ್ಥಿತಿ ಆಗಿರಬಹುದು. ದಯವಿಟ್ಟು ತಕ್ಷಣ ಹತ್ತಿರದ ಆಸ್ಪತ್ರೆಗೆ ಹೋಗಿ ಅಥವಾ 112 ಗೆ ಕರೆ ಮಾಡಿ.",
        "crisis": ("ನೀವು ಅನುಭವಿಸುತ್ತಿರುವುದು ಬಹಳ ಮುಖ್ಯ, ಮತ್ತು ನೀವು ಒಬ್ಬರೇ ಅಲ್ಲ. ದಯವಿಟ್ಟು ಈಗಲೇ ನಂಬಿಕೆಯ ವ್ಯಕ್ತಿಯೊಂದಿಗೆ ಮಾತನಾಡಿ. "
                   "ತಕ್ಷಣದ ಸಹಾಯಕ್ಕಾಗಿ 112 ಗೆ ಕರೆ ಮಾಡಿ, ಅಥವಾ Tele-MANAS ಸಹಾಯವಾಣಿ 14416 ಗೆ ಸಂಪರ್ಕಿಸಿ."),
        "disclaimer": ("ಈ ಆ್ಯಪ್ ಆರೋಗ್ಯ ಜಾಗೃತಿಗಾಗಿ ಮಾತ್ರ. ಇದು ವೈದ್ಯರ ಸಲಹೆಗೆ ಪರ್ಯಾಯವಲ್ಲ. "
                       "ಯಾವುದೇ ಚಿಂತೆ ಇದ್ದರೆ ಆರೋಗ್ಯ ಕಾರ್ಯಕರ್ತರು ಅಥವಾ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ."),
        "disclaimer_short": "ಜಾಗೃತಿ ಮಾಹಿತಿ ಮಾತ್ರ, ವೈದ್ಯಕೀಯ ಸಲಹೆ ಅಲ್ಲ.",
        "sources": "ಬಳಸಿದ ಮೂಲಗಳು",
        "relevance": "ಹೊಂದಾಣಿಕೆ",
        "thinking": "ವಿಶ್ವಾಸಾರ್ಹ ಆರೋಗ್ಯ ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಲಾಗುತ್ತಿದೆ...",
        "no_info": ("ನನ್ನ ಆರೋಗ್ಯ ಟಿಪ್ಪಣಿಗಳಲ್ಲಿ ಈ ಬಗ್ಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಮಾಹಿತಿ ಇಲ್ಲ. "
                    "ದಯವಿಟ್ಟು ಹತ್ತಿರದ ಆರೋಗ್ಯ ಕೇಂದ್ರಕ್ಕೆ ಭೇಟಿ ನೀಡಿ ಅಥವಾ ವೈದ್ಯರು ಅಥವಾ ಆಶಾ ಕಾರ್ಯಕರ್ತರೊಂದಿಗೆ ಮಾತನಾಡಿ."),
        "error": "ಕ್ಷಮಿಸಿ, ಉತ್ತರ ಪಡೆಯುವಾಗ ಏನೋ ತಪ್ಪಾಯಿತು. ದಯವಿಟ್ಟು ಸ್ವಲ್ಪ ಸಮಯದ ನಂತರ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        "no_key": "API ಕೀ ಸಿಗಲಿಲ್ಲ. ನಿಮ್ಮ .env ಫೈಲ್‌ಗೆ GEMINI_API_KEY ಸೇರಿಸಿ (README ನೋಡಿ).",
        "privacy": "ಯಾವುದೇ ಸಂಭಾಷಣೆಯನ್ನು ಉಳಿಸಲಾಗುವುದಿಲ್ಲ.",
        "clear": "ಚಾಟ್ ತೆರವುಗೊಳಿಸಿ",
        "language": "Language / भाषा / ಭಾಷೆ",
    },
}
