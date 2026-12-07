from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.desired_instance_type import DesiredInstanceTypeOrStr


class ScalingParameters(SdkBaseModel):
    desired_instance_type: Optional[DesiredInstanceTypeOrStr] = Field(default=UNSET, alias="DesiredInstanceType")
    """The instance type that you want to preconfigure for your domain. For example, search.m1.small."""

    desired_replication_count: Optional[int] = Field(default=UNSET, alias="DesiredReplicationCount")
    """The number of replicas you want to preconfigure for each index partition."""

    desired_partition_count: Optional[int] = Field(default=UNSET, alias="DesiredPartitionCount")
    """The number of partitions you want to preconfigure for your domain. Only valid when you select m2.2xlarge as the
    desired instance type."""


class ScalingParametersDict(TypedDict):
    desired_instance_type: NotRequired[DesiredInstanceTypeOrStr]
    desired_replication_count: NotRequired[int]
    desired_partition_count: NotRequired[int]
