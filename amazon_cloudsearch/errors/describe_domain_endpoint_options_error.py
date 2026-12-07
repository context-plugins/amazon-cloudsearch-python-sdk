from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDomainEndpointOptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDomainEndpointOptionsError:
    def map(self, status_code: int, content: bytes) -> DescribeDomainEndpointOptionsErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_domain_endpoint_options_error_mapper: Final[
    ErrorMapper[DescribeDomainEndpointOptionsErrorBody]
] = _DescribeDomainEndpointOptionsError()
