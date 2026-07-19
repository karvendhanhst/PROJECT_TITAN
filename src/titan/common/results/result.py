"""
Project Titan - Generic Result type.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Generic, TypeVar

from titan.common.results.error import Error

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Result(Generic[T]):
    """
    Represents the outcome of an operation.
    """

    success: bool

    value: T | None = None

    errors: tuple[Error, ...] = ()

    warnings: tuple[str, ...] = ()

    execution_time_ms: float = 0.0

    @classmethod
    def ok(
        cls,
        value: T,
        *,
        warnings: tuple[str, ...] = (),
        execution_time_ms: float = 0.0,
    ) -> "Result[T]":
        """
        Create a successful result.
        """

        return cls(
            success=True,
            value=value,
            warnings=warnings,
            execution_time_ms=execution_time_ms,
        )

    @classmethod
    def fail(
        cls,
        *errors: Error,
        warnings: tuple[str, ...] = (),
        execution_time_ms: float = 0.0,
    ) -> "Result[T]":
        """
        Create a failed result.
        """

        return cls(
            success=False,
            value=None,
            errors=errors,
            warnings=warnings,
            execution_time_ms=execution_time_ms,
        )