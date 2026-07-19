from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter
from typing import Generic
from typing import TypeVar

from titan.common.pipeline.context import PipelineContext
from titan.common.pipeline.stage import Stage
from titan.common.results.result import Result

T = TypeVar("T")


@dataclass(slots=True)
class Pipeline(Generic[T]):
    """
    Executes a sequence of processing stages.
    """

    stages: tuple[Stage[T], ...]

    def run(
        self,
        context: PipelineContext[T],
    ) -> Result[PipelineContext[T]]:

        start = perf_counter()

        current = context

        for stage in self.stages:

            if not stage.enabled:
                continue

            result = stage.processor.process(current)

            if not result.success:
                return Result.fail(
                    *result.errors,
                    warnings=result.warnings,
                    execution_time_ms=(
                        perf_counter() - start
                    ) * 1000,
                )

            current = result.value

        return Result.ok(
            current,
            execution_time_ms=(
                perf_counter() - start
            ) * 1000,
        )