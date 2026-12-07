from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IndexDocumentsRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")


class IndexDocumentsRequestDict(TypedDict):
    domain_name: str
