from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSuggestersRequest(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain you want to describe."""

    suggester_names: Optional[list[str]] = Field(default=UNSET, alias="SuggesterNames")
    """The suggesters you want to describe."""

    deployed: Optional[bool] = Field(default=UNSET, alias="Deployed")
    """Whether to display the deployed configuration (true) or include any pending changes (false). Defaults to
    false."""


class DescribeSuggestersRequestDict(TypedDict):
    domain_name: str
    suggester_names: NotRequired[list[str]]
    deployed: NotRequired[bool]
