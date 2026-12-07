from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAnalysisSchemesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAnalysisSchemesError:
    def map(self, status_code: int, content: bytes) -> DescribeAnalysisSchemesErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_analysis_schemes_error_mapper: Final[
    ErrorMapper[DescribeAnalysisSchemesErrorBody]
] = _DescribeAnalysisSchemesError()
