from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .index_field import IndexField, IndexFieldDict
from .option_status import OptionStatus, OptionStatusDict


class IndexFieldStatus(SdkBaseModel):
    options: IndexField = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class IndexFieldStatusDict(TypedDict):
    options: IndexFieldDict
    status: OptionStatusDict
