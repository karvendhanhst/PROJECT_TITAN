def test_ok_result():
    result = Result.ok(42)

    assert result.success is True
    assert result.value == 42
    assert result.errors == ()


def test_failed_result():
    error = Error(
        code="TEST001",
        message="Failure",
    )

    result = Result.fail(error)

    assert result.success is False
    assert result.value is None
    assert result.errors == (error,)