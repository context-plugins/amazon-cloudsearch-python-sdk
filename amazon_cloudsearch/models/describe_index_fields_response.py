from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .index_field_status import IndexFieldStatus, IndexFieldStatusDict


class DescribeIndexFieldsResponse(SdkBaseModel):
    index_fields: list[IndexFieldStatus] = Field(alias="IndexFields")
    """The index fields configured for the domain."""


class DescribeIndexFieldsResponseDict(TypedDict):
    index_fields: list[IndexFieldStatusDict]
