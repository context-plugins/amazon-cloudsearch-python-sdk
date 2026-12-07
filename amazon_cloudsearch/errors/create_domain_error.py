from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDomainErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDomainError:
    def map(self, status_code: int, content: bytes) -> CreateDomainErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_domain_error_mapper: Final[ErrorMapper[CreateDomainErrorBody]] = _CreateDomainError()
