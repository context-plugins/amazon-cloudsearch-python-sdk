from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limits import Limits, LimitsDict
from .service_endpoint import ServiceEndpoint, ServiceEndpointDict


class DomainStatus(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    domain_name: str = Field(alias="DomainName")
    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    created: Optional[bool] = Field(default=UNSET, alias="Created")
    """True if the search domain is created. It can take several minutes to initialize a domain when CreateDomain is
    called. Newly created search domains are returned from DescribeDomains with a false value for Created until domain
    creation is complete."""

    deleted: Optional[bool] = Field(default=UNSET, alias="Deleted")
    """True if the search domain has been deleted. The system must clean up resources dedicated to the search domain
    when DeleteDomain is called. Newly deleted search domains are returned from DescribeDomains with a true value for
    IsDeleted for several minutes until resource cleanup is complete."""

    doc_service: Optional[ServiceEndpoint] = Field(default=UNSET, alias="DocService")
    search_service: Optional[ServiceEndpoint] = Field(default=UNSET, alias="SearchService")
    requires_index_documents: bool = Field(alias="RequiresIndexDocuments")
    """True if IndexDocuments needs to be called to activate the current domain configuration."""

    processing: Optional[bool] = Field(default=UNSET, alias="Processing")
    """True if processing is being done to activate the current domain configuration."""

    search_instance_type: Optional[str] = Field(default=UNSET, alias="SearchInstanceType")
    """The instance type that is being used to process search requests."""

    search_partition_count: Optional[int] = Field(default=UNSET, alias="SearchPartitionCount")
    """The number of partitions across which the search index is spread."""

    search_instance_count: Optional[int] = Field(default=UNSET, alias="SearchInstanceCount")
    """The number of search instances that are available to process search requests."""

    limits: Optional[Limits] = Field(default=UNSET, alias="Limits")


class DomainStatusDict(TypedDict):
    domain_id: str
    domain_name: str
    arn: NotRequired[str]
    created: NotRequired[bool]
    deleted: NotRequired[bool]
    doc_service: NotRequired[ServiceEndpointDict]
    search_service: NotRequired[ServiceEndpointDict]
    requires_index_documents: bool
    processing: NotRequired[bool]
    search_instance_type: NotRequired[str]
    search_partition_count: NotRequired[int]
    search_instance_count: NotRequired[int]
    limits: NotRequired[LimitsDict]
