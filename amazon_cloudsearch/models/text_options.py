from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TextOptions(SdkBaseModel):
    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """A value to use for the field if the field isn't specified for a document."""

    source_field: Optional[str] = Field(default=UNSET, alias="SourceField")
    return_enabled: Optional[bool] = Field(default=UNSET, alias="ReturnEnabled")
    """Whether the contents of the field can be returned in the search results."""

    sort_enabled: Optional[bool] = Field(default=UNSET, alias="SortEnabled")
    """Whether the field can be used to sort the search results."""

    highlight_enabled: Optional[bool] = Field(default=UNSET, alias="HighlightEnabled")
    """Whether highlights can be returned for the field."""

    analysis_scheme: Optional[str] = Field(default=UNSET, alias="AnalysisScheme")
    """The name of an analysis scheme for a text field."""


class TextOptionsDict(TypedDict):
    default_value: NotRequired[str]
    source_field: NotRequired[str]
    return_enabled: NotRequired[bool]
    sort_enabled: NotRequired[bool]
    highlight_enabled: NotRequired[bool]
    analysis_scheme: NotRequired[str]
