import json

from titan.domain.account.account import Account
from titan.taxonomy.loader import TaxonomyLoader


def test_load_single_file(tmp_path) -> None:
    data = {
        "account": "revenue",
        "display_name": "Revenue",
        "statement": "income",
        "account_type": "income",
        "nature": "operating",
        "aliases": [
            "Sales"
        ],
        "required": True,
    }

    file = tmp_path / "revenue.json"

    file.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    loader = TaxonomyLoader()

    definition = loader.load_file(file)

    assert definition.account == Account.REVENUE

    assert definition.required