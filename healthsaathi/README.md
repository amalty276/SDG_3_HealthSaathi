# HealthSaathi 🩺

A multilingual AI health-awareness assistant for rural communities, built for **UN SDG 3: Good Health and Well-being**.

Users ask a health question in **English, Hindi or Kannada** and get a short, simple answer grounded in a curated health knowledge base, with sources shown and a clear **"see a doctor now"** alert for emergency symptoms.

> ⚠️ **Not medical advice.** HealthSaathi gives awareness information only. It does not diagnose, and it does not recommend prescription medicines or doses.

## How it works

1. **Red-flag check** (`safety.py`): rule-based, runs before the AI. Emergency words (chest pain, breathing trouble, snakebite, and similar) trigger an urgent alert with 112. Self-harm language shows support information only.
2. **Retrieval** (`rag.py`): the question is embedded with Gemini (`gemini-embedding-001`) and matched against the notes in `knowledge/` using FAISS.
3. **Grounded answer** (`assistant.py`): Gemini (`gemini-2.5-flash`) answers using only the retrieved passages, in the user's language. If nothing relevant is found, the app says so instead of guessing.
4. **UI** (`app.py`): a Streamlit chat with a language selector, sample questions, and a "Sources used" panel.

## Setup

```bash
git clone <your-repo-url>
cd healthsaathi
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then paste your key into .env
streamlit run app.py
```

Get a free API key at <https://aistudio.google.com/apikey>. The first run embeds the knowledge base once and caches it in `.cache/`.

Run the offline safety tests (no API key needed):

```bash
python test_safety.py
```

## Project structure

```
app.py            Streamlit interface
safety.py         Red-flag and crisis detection
rag.py            Knowledge base loading, embeddings, FAISS search
assistant.py      Prompt and Gemini answer generation
i18n.py           English / Hindi / Kannada interface text
knowledge/        Health notes (one .md file per topic)
test_safety.py    Offline tests for the safety rules
```

## Improving the knowledge base

The files in `knowledge/` are short **starter notes** that summarise widely published first-aid and public-health guidance. Before real-world use, replace or extend them with text from official sources (WHO, Ministry of Health and Family Welfare, NHM) and have them reviewed by a medical professional. Format: `# Title`, a `Reference:` line, then `## Section` blocks. Delete the `.cache/` folder after editing so the notes are re-embedded.

## Tuning

- `MIN_SCORE` in `.env` (default `0.55`) sets how close a passage must be to count as relevant. Raise it if answers use unrelated notes; lower it if good questions get "no information".
- `GEN_MODEL` and `EMBED_MODEL` can be changed in `.env` if Google renames or retires a model.

## Known limitations

- Free-tier API limits can slow or pause responses during heavy use.
- Hindi and Kannada interface text should be proofread by a native speaker.
- Red-flag detection is keyword-based and cannot catch every phrasing.
- Verify the helpline numbers (112, Tele-MANAS 14416) before any public demo.

## Future scope

Voice input and output, more Indian languages, WhatsApp/SMS access, an offline mobile app, a nearby health-facility finder, and a maternal and child health module.

## License

Add a license of your choice (for example MIT) before making the repository public.
