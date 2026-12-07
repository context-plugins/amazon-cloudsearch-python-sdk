from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DefineIndexField2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DefineIndexField2Error:
    def map(self, status_code: int, content: bytes) -> DefineIndexField2ErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


define_index_field2_error_mapper: Final[ErrorMapper[DefineIndexField2ErrorBody]] = _DefineIndexField2Error()
