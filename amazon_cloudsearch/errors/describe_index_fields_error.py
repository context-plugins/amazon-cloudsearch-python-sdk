from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeIndexFieldsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeIndexFieldsError:
    def map(self, status_code: int, content: bytes) -> DescribeIndexFieldsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_index_fields_error_mapper: Final[ErrorMapper[DescribeIndexFieldsErrorBody]] = _DescribeIndexFieldsError()
