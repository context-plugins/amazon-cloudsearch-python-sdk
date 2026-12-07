from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAnalysisSchemeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnalysisSchemeError:
    def map(self, status_code: int, content: bytes) -> DeleteAnalysisSchemeErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_analysis_scheme_error_mapper: Final[ErrorMapper[DeleteAnalysisSchemeErrorBody]] = _DeleteAnalysisSchemeError()
