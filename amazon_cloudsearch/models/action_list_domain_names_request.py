from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionListDomainNamesRequest(SdkBaseModel):
    action: Literal["ListDomainNames"] = Field(default="ListDomainNames", alias="Action")
    version: Literal["2013-01-01"] = Field(default="2013-01-01", alias="Version")


class ActionListDomainNamesRequestDict(TypedDict):
    action: Literal["ListDomainNames"]
    version: Literal["2013-01-01"]
