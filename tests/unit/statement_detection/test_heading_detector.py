def test_empty():
    detector = HeadingDetector()

    assert detector.detect("") is None