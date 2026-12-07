from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ResourceNotFoundExceptionDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
