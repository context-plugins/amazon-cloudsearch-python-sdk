from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIndexFieldRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    index_field_name: str = Field(alias="IndexFieldName")
    """The name of the index field your want to remove from the domain's indexing options."""


class DeleteIndexFieldRequestDict(TypedDict):
    domain_name: str
    index_field_name: str
