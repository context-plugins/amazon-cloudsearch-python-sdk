from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeServiceAccessPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeServiceAccessPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeServiceAccessPoliciesErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_service_access_policies_error_mapper: Final[
    ErrorMapper[DescribeServiceAccessPoliciesErrorBody]
] = _DescribeServiceAccessPoliciesError()
