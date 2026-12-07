from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionIndexDocumentsRequest(SdkBaseModel):
    action: Literal["IndexDocuments"] = Field(default="IndexDocuments", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")


class ActionIndexDocumentsRequestDict(TypedDict):
    action: Literal["IndexDocuments"]
    version: Literal["2013-01-01"]
    domain_name: str
