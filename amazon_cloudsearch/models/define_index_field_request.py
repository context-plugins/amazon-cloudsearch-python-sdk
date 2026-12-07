from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .index_field import IndexField, IndexFieldDict


class DefineIndexFieldRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    index_field: IndexField = Field(alias="IndexField")


class DefineIndexFieldRequestDict(TypedDict):
    domain_name: str
    index_field: IndexFieldDict
