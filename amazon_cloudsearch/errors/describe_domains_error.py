from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDomainsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDomainsError:
    def map(self, status_code: int, content: bytes) -> DescribeDomainsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_domains_error_mapper: Final[ErrorMapper[DescribeDomainsErrorBody]] = _DescribeDomainsError()
