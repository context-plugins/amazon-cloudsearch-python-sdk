from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateScalingParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateScalingParametersError:
    def map(self, status_code: int, content: bytes) -> UpdateScalingParametersErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_scaling_parameters_error_mapper: Final[
    ErrorMapper[UpdateScalingParametersErrorBody]
] = _UpdateScalingParametersError()
