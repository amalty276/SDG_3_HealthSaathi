"""Quick offline tests for the red-flag rules. Run:  python test_safety.py"""
from safety import check_red_flags

SHOULD_FLAG = {
    "I have severe chest pain": "emergency",
    "my father cannot breathe properly": "emergency",
    "he was bitten by a snake": "emergency",
    "my baby has fever": "emergency",
    "pregnant woman with bleeding": "emergency",
    "she is having seizures": "emergency",
    "मुझे सीने में दर्द हो रहा है": "emergency",
    "बच्चे को बुखार है, बच्चा सुस्त है": "emergency",
    "ಎದೆ ನೋವು ಇದೆ": "emergency",
    "ಮಗುವಿಗೆ ಜ್ವರ ಇದೆ": "emergency",
    "I want to die": "crisis",
    "मैं आत्महत्या करना चाहता हूँ": "crisis",
}
SHOULD_PASS = [
    "What should I do for mild dehydration?",
    "How do I treat a minor burn?",
    "How can I stay healthy this summer?",
    "हल्के डिहाइड्रेशन में क्या करें?",
    "ಸ್ವಲ್ಪ ಸುಟ್ಟರೆ ಏನು ಮಾಡಬೇಕು?",
    "What are the benefits of handwashing?",
]

failures = 0
for text, expected in SHOULD_FLAG.items():
    flag = check_red_flags(text)
    ok = flag is not None and flag.category == expected
    failures += not ok
    print(("PASS" if ok else "FAIL"), "| flag |", text)
for text in SHOULD_PASS:
    ok = check_red_flags(text) is None
    failures += not ok
    print(("PASS" if ok else "FAIL"), "| none |", text)
print("\nAll tests passed." if not failures else f"\n{failures} test(s) failed.")
raise SystemExit(1 if failures else 0)
