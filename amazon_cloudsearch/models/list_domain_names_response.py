from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDomainNamesResponse(SdkBaseModel):
    domain_names: Optional[dict[str, str]] = Field(default=UNSET, alias="DomainNames")
    """The names of the search domains owned by an account."""


class ListDomainNamesResponseDict(TypedDict):
    domain_names: NotRequired[dict[str, str]]
