from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateServiceAccessPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateServiceAccessPoliciesError:
    def map(self, status_code: int, content: bytes) -> UpdateServiceAccessPoliciesErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_service_access_policies_error_mapper: Final[
    ErrorMapper[UpdateServiceAccessPoliciesErrorBody]
] = _UpdateServiceAccessPoliciesError()
