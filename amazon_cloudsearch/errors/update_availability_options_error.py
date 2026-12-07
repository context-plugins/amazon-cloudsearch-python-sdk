from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAvailabilityOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAvailabilityOptionsError:
    def map(self, status_code: int, content: bytes) -> UpdateAvailabilityOptionsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_availability_options_error_mapper: Final[
    ErrorMapper[UpdateAvailabilityOptionsErrorBody]
] = _UpdateAvailabilityOptionsError()
