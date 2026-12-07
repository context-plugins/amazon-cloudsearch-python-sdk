from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TextArrayOptions(SdkBaseModel):
    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """A value to use for the field if the field isn't specified for a document."""

    source_fields: Optional[str] = Field(default=UNSET, alias="SourceFields")
    """A list of source fields to map to the field."""

    return_enabled: Optional[bool] = Field(default=UNSET, alias="ReturnEnabled")
    """Whether the contents of the field can be returned in the search results."""

    highlight_enabled: Optional[bool] = Field(default=UNSET, alias="HighlightEnabled")
    """Whether highlights can be returned for the field."""

    analysis_scheme: Optional[str] = Field(default=UNSET, alias="AnalysisScheme")
    """The name of an analysis scheme for a text-array field."""


class TextArrayOptionsDict(TypedDict):
    default_value: NotRequired[str]
    source_fields: NotRequired[str]
    return_enabled: NotRequired[bool]
    highlight_enabled: NotRequired[bool]
    analysis_scheme: NotRequired[str]
