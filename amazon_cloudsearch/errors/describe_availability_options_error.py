from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAvailabilityOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAvailabilityOptionsError:
    def map(self, status_code: int, content: bytes) -> DescribeAvailabilityOptionsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_availability_options_error_mapper: Final[
    ErrorMapper[DescribeAvailabilityOptionsErrorBody]
] = _DescribeAvailabilityOptionsError()
