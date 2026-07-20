"""
Defines metadata for a canonical financial account.
"""

from dataclasses import dataclass, field

from titan.domain.account.account import Account
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType


@dataclass(frozen=True, slots=True)
class AccountDefinition:
    """
    Represents the metadata for a canonical account.

    This class is the foundation of Titan's Financial Knowledge Base.
    """

    account: Account

    display_name: str

    statement: StatementType

    account_type: AccountType

    nature: AccountNature

    aliases: tuple[str, ...] = field(default_factory=tuple)

    required: bool = False

    parent: Account | None = None

    description: str = ""

    @property
    def has_aliases(self) -> bool:
        """Return True if aliases exist."""
        return len(self.aliases) > 0

    @property
    def alias_count(self) -> int:
        """Return number of aliases."""
        return len(self.aliases)