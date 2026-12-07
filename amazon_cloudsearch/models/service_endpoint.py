from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceEndpoint(SdkBaseModel):
    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")


class ServiceEndpointDict(TypedDict):
    endpoint: NotRequired[str]
