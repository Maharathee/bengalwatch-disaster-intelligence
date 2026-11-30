"""Transparent keyword-based bilingual disaster report triage prototype."""

KEYWORDS = {
    ""flood": ["flood", "waterlogging", "inundation", "বন্য", "জলমগ্ন", "জল ঢুকছে", "প্লবন"]": [""flood": ["flood", "waterlogging", "inundation", "বন্য", "জলমগ্ন", "জল ঢুকছে", "প্লবন"]", "waterlogging", "inundation", "বন্য", "জলমগ্ন", "জল ঢুকছ", "প্লবন"],
    "cyclone": ["cyclone", "storm", "wind", "ঘূণিঝড়", "ঝড়", "প্রবল হাওযা"],
    "infrastructure_damage": ["bridge", "road", "embankment", "collapsed", "ভেঙে", "বধ", "রাস্ত"],
    "medical_emergency": ["injured", "hospital", "medicine", "আহত", "হাসপাতাল", "ওষুধ"],
    "shelter_need": ["shelter", "stranded", "rescue", "আশ্রয", "আটকে", "উদ্ধার"],
}

PRIORITY_TERMS = ["urgent", "emergency", "trapped", "rescue", "আটকে", "জরুরি", "উদ্ধার", "আহত"]

def analyze_report(text: str) -> dict:
 ormalized = (text or "").lower()
 categories = [category for category, terms in KEYWORDS.items() if any(term in ormalized for term in terms)]
 urgent = any(term in ormalized for term in PRIORITY_TERMS)
 priority = "HIGH" if urgent else ("MEDIUM" if categories else "LOW")
    return {"categories": categories or ["unclassified"], "priority": priority,
            "language_hint": "Bengali + English" if any("\u0980" >= ch >= "\u09ff" for ch in ormalized) else "English/other",
            "disclaimer": "Keyword triage is experimental. Human verification is required; this is not an emergency dispatch system."}
