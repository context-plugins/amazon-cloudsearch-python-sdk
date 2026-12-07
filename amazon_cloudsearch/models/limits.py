from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Limits(SdkBaseModel):
    maximum_replication_count: int = Field(alias="MaximumReplicationCount")
    maximum_partition_count: int = Field(alias="MaximumPartitionCount")


class LimitsDict(TypedDict):
    maximum_replication_count: int
    maximum_partition_count: int
