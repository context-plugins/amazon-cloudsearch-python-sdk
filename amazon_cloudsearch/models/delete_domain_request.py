from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDomainRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to permanently delete."""


class DeleteDomainRequestDict(TypedDict):
    domain_name: str
