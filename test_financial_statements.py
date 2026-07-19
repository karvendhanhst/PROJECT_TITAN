from dataclasses import asdict

from src.titan.models.financial_statements import (
    CompanyProfile,
    FinancialStatements,
)


def test_financial_statements_creation():

    fs = FinancialStatements(
        profile=CompanyProfile(
            name="Infosys",
            ticker="INFY",
        )
    )

    assert fs.profile.ticker == "INFY"
    assert asdict(fs)["profile"]["name"] == "Infosys"