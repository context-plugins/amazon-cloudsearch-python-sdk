from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_status import DomainStatus, DomainStatusDict


class DeleteDomainResponse(SdkBaseModel):
    domain_status: Optional[DomainStatus] = Field(default=UNSET, alias="DomainStatus")


class DeleteDomainResponseDict(TypedDict):
    domain_status: NotRequired[DomainStatusDict]
