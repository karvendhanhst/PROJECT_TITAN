from titan.statement_detection.keyword_engine import KeywordEngine

def test_empty_text():
    engine = KeywordEngine()

    assert engine.score("") == 0.0