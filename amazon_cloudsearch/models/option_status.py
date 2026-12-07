from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class OptionStatus(SdkBaseModel):
    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """A timestamp for when this option was created."""

    update_date: RFC3339DateTime = Field(alias="UpdateDate")
    """A timestamp for when this option was last updated."""

    update_version: Optional[int] = Field(default=UNSET, alias="UpdateVersion")
    """A unique integer that indicates when this option was last updated."""

    state: StateOrStr = Field(alias="State")
    """The state of processing a change to an option. Possible values: RequiresIndexDocuments: the option's latest value
    will not be deployed until IndexDocuments has been called and indexing is complete. Processing: the option's latest
    value is in the process of being activated. Active: the option's latest value is completely deployed.
    FailedToValidate: the option value is not compatible with the domain's data and cannot be used to index the data.
    You must either modify the option value or update or remove the incompatible documents."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="PendingDeletion")
    """Indicates that the option will be deleted once processing is complete."""


class OptionStatusDict(TypedDict):
    creation_date: RFC3339DateTime
    update_date: RFC3339DateTime
    update_version: NotRequired[int]
    state: StateOrStr
    pending_deletion: NotRequired[bool]
