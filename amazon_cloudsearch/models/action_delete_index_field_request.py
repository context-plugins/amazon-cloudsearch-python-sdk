from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteIndexFieldRequest(SdkBaseModel):
    action: Literal["DeleteIndexField"] = Field(default="DeleteIndexField", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")
    domain_name: str = Field(alias="DomainName")
    index_field_name: str = Field(alias="IndexFieldName")
    """The name of the index field your want to remove from the domain's indexing options."""


class ActionDeleteIndexFieldRequestDict(TypedDict):
    action: Literal["DeleteIndexField"]
    version: Literal["2013-01-01"]
    domain_name: str
    index_field_name: str
