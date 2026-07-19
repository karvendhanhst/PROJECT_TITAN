from __future__ import annotations

from typing import Generic
from typing import Protocol
from typing import TypeVar

from titan.common.pipeline.context import PipelineContext
from titan.common.results.result import Result

T = TypeVar("T")


class Processor(Protocol, Generic[T]):
    """
    A processing unit within a Titan pipeline.
    """

    def process(
        self,
        context: PipelineContext[T],
    ) -> Result[PipelineContext[T]]:
        """
        Process a pipeline context.
        """