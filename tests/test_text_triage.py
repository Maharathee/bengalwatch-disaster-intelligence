from bengalwatch.text_triage import analyze_report


def test_bengali_flood_report_is_detected():
 result = analyze_report("বন্যা: বাঁধ ভেঙে গ্রামে জল ঢুকছে")
    assert "flood" in result["categories"]
    assert "infrastructure_damage" in result["categories"]


def test_urgent_report_gets_high_priority():
 result = analyze_report("People are trapped and need rescue urgently")
    assert result["priority"] == "HIGH"


def test_unclassified_report_is_low_priority():
 result = analyze_report("Good morning everyone")
    assert result["priority"] == "LOW"
    assert result["categories"] == ["unclassified"]
