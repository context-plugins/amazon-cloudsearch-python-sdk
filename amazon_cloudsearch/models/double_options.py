from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DoubleOptions(SdkBaseModel):
    default_value: Optional[float] = Field(default=UNSET, alias="DefaultValue")
    """A value to use for the field if the field isn't specified for a document. This can be important if you are using
    the field in an expression and that field is not present in every document."""

    source_field: Optional[str] = Field(default=UNSET, alias="SourceField")
    """The name of the source field to map to the field."""

    facet_enabled: Optional[bool] = Field(default=UNSET, alias="FacetEnabled")
    """Whether facet information can be returned for the field."""

    search_enabled: Optional[bool] = Field(default=UNSET, alias="SearchEnabled")
    """Whether the contents of the field are searchable."""

    return_enabled: Optional[bool] = Field(default=UNSET, alias="ReturnEnabled")
    """Whether the contents of the field can be returned in the search results."""

    sort_enabled: Optional[bool] = Field(default=UNSET, alias="SortEnabled")
    """Whether the field can be used to sort the search results."""


class DoubleOptionsDict(TypedDict):
    default_value: NotRequired[float]
    source_field: NotRequired[str]
    facet_enabled: NotRequired[bool]
    search_enabled: NotRequired[bool]
    return_enabled: NotRequired[bool]
    sort_enabled: NotRequired[bool]
