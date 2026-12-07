from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .index_field_status import IndexFieldStatus, IndexFieldStatusDict


class DefineIndexFieldResponse(SdkBaseModel):
    index_field: IndexFieldStatus = Field(alias="IndexField")


class DefineIndexFieldResponseDict(TypedDict):
    index_field: IndexFieldStatusDict
