def test_empty_text():
    engine = KeywordEngine()

    assert engine.score("") == 0.0