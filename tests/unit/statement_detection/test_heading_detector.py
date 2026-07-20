from titan.statement_detection.heading_detector import HeadingDetector
def test_empty():
    detector = HeadingDetector()

    assert detector.detect("") is None