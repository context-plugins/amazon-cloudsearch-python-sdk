from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .index_field import IndexField, IndexFieldDict


class ActionDefineIndexFieldRequest(SdkBaseModel):
    action: Literal["DefineIndexField"] = Field(default="DefineIndexField", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    index_field: IndexField = Field(alias="IndexField")


class ActionDefineIndexFieldRequestDict(TypedDict):
    action: Literal["DefineIndexField"]
    version: Literal["2013-01-01"]
    domain_name: str
    index_field: IndexFieldDict
