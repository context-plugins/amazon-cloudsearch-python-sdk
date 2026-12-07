from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDomainEndpointOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDomainEndpointOptionsError:
    def map(self, status_code: int, content: bytes) -> UpdateDomainEndpointOptionsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_domain_endpoint_options_error_mapper: Final[
    ErrorMapper[UpdateDomainEndpointOptionsErrorBody]
] = _UpdateDomainEndpointOptionsError()
