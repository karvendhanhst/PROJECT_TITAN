from titan.valuation.enterprise_value.engine import (
    EnterpriseValueEngine,
)
from titan.valuation.enterprise_value.models import (
    EnterpriseValueRequest,
)


def test_engine():

    engine = EnterpriseValueEngine()

    result = engine.calculate(
        EnterpriseValueRequest(
            discounted_fcffs=(
                100,
                120,
                140,
            ),
            discounted_terminal_value=1500,
        )
    )

    assert result.enterprise_value == 1860