from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDomainRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """A name for the domain you are creating. Allowed characters are a-z (lower-case letters), 0-9, and hyphen (-).
    Domain names must start with a letter or number and be at least 3 and no more than 28 characters long."""


class CreateDomainRequestDict(TypedDict):
    domain_name: str
