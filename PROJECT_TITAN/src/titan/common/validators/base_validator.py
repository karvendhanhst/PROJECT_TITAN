"""
Base validator for Titan.

All validators should inherit from BaseValidator and implement
the validate() method.

Validators are responsible only for validating requests.
They must not perform calculations or mutate data.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

TRequest = TypeVar("TRequest")


class BaseValidator(ABC, Generic[TRequest]):
    """
    Abstract base class for all validators.

    Child classes must implement the validate() method.
    """

    @abstractmethod
    def validate(self, request: TRequest) -> None:
        """
        Validate the supplied request.

        Parameters
        ----------
        request : TRequest
            Request object to validate.

        Raises
        ------
        ValidationError
            If validation fails.
        """
        raise NotImplementedError