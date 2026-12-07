from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State(str, Enum):
    """The state of processing a change to an option. Possible values: RequiresIndexDocuments: the option's latest value
    will not be deployed until IndexDocuments has been called and indexing is complete. Processing: the option's latest
    value is in the process of being activated. Active: the option's latest value is completely deployed.
    FailedToValidate: the option value is not compatible with the domain's data and cannot be used to index the data.
    You must either modify the option value or update or remove the incompatible documents."""

    REQUIRES_INDEX_DOCUMENTS = "RequiresIndexDocuments"
    PROCESSING = "Processing"
    ACTIVE = "Active"
    FAILED_TO_VALIDATE = "FailedToValidate"

    __str__ = str.__str__


StateOrStr: TypeAlias = Annotated[State | str, open_enum_validator(State)]
