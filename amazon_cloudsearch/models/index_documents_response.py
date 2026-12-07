from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndexDocumentsResponse(SdkBaseModel):
    field_names: Optional[list[str]] = Field(default=UNSET, alias="FieldNames")
    """The names of the fields that are currently being indexed."""


class IndexDocumentsResponseDict(TypedDict):
    field_names: NotRequired[list[str]]
