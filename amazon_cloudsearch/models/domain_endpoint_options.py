from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tls_security_policy import TlsSecurityPolicyOrStr


class DomainEndpointOptions(SdkBaseModel):
    enforce_https: Optional[bool] = Field(default=UNSET, alias="EnforceHTTPS")
    """Whether the domain is HTTPS only enabled."""

    tls_security_policy: Optional[TlsSecurityPolicyOrStr] = Field(default=UNSET, alias="TLSSecurityPolicy")
    """The minimum required TLS version"""


class DomainEndpointOptionsDict(TypedDict):
    enforce_https: NotRequired[bool]
    tls_security_policy: NotRequired[TlsSecurityPolicyOrStr]
