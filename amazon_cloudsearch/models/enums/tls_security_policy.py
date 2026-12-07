from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TlsSecurityPolicy(str, Enum):
    """The minimum required TLS version"""

    POLICY_MIN_TLS_1_0_2019_07 = "Policy-Min-TLS-1-0-2019-07"
    POLICY_MIN_TLS_1_2_2019_07 = "Policy-Min-TLS-1-2-2019-07"

    __str__ = str.__str__


TlsSecurityPolicyOrStr: TypeAlias = Annotated[TlsSecurityPolicy | str, open_enum_validator(TlsSecurityPolicy)]
