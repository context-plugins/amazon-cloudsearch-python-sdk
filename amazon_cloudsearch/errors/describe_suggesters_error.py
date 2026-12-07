from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSuggestersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSuggestersError:
    def map(self, status_code: int, content: bytes) -> DescribeSuggestersErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_suggesters_error_mapper: Final[ErrorMapper[DescribeSuggestersErrorBody]] = _DescribeSuggestersError()
