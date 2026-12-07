from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.describe_domains_error import DescribeDomainsErrorBody, describe_domains_error_mapper
from ..errors.index_documents_error import IndexDocumentsErrorBody, index_documents_error_mapper
from ..models.action_create_domain_request import ActionCreateDomainRequest, ActionCreateDomainRequestDict
from ..models.action_delete_domain_request import ActionDeleteDomainRequest, ActionDeleteDomainRequestDict
from ..models.action_describe_domains_request import ActionDescribeDomainsRequest, ActionDescribeDomainsRequestDict
from ..models.action_index_documents_request import ActionIndexDocumentsRequest, ActionIndexDocumentsRequestDict
from ..server.server import Server


class Domains:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainsWithRawResponse(client, server, auth)

    def create_domain(
        self,
        body: ActionCreateDomainRequest | ActionCreateDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new search domain. For more information, see Creating a Search Domain in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException;
                ResourceAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_domain(body, request_options=request_options))

    def delete_domain(
        self,
        body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be
        recovered. For more information, see Deleting a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_domain(body, request_options=request_options))

    def describe_domains(
        self,
        body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the search domains owned by this account. Can be limited to specific domains. Shows
        all domains by default. To get the number of searchable documents in a domain, use the console or submit a
        matchall request to your domain's search endpoint: q=matchall&amp;q.parser=structured&amp;size=0. For more
        information, see Getting Information about a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_domains(body, request_options=request_options))

    def index_documents(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Tells the search domain to start indexing its documents using the latest indexing options. This operation
        must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.index_documents(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DomainsWithRawResponse:
        return self._with_raw_response


class AsyncDomains:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainsWithRawResponse(client, server, auth)

    async def create_domain(
        self,
        body: ActionCreateDomainRequest | ActionCreateDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new search domain. For more information, see Creating a Search Domain in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException;
                ResourceAlreadyExistsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_domain(body, request_options=request_options))

    async def delete_domain(
        self,
        body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be
        recovered. For more information, see Deleting a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_domain(body, request_options=request_options))

    async def describe_domains(
        self,
        body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the search domains owned by this account. Can be limited to specific domains. Shows
        all domains by default. To get the number of searchable documents in a domain, use the console or submit a
        matchall request to your domain's search endpoint: q=matchall&amp;q.parser=structured&amp;size=0. For more
        information, see Getting Information about a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_domains(body, request_options=request_options))

    async def index_documents(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Tells the search domain to start indexing its documents using the latest indexing options. This operation
        must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.index_documents(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDomainsWithRawResponse:
        return self._with_raw_response


class DomainsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain(
        self,
        body: ActionCreateDomainRequest | ActionCreateDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDomainErrorBody]:
        """Creates a new search domain. For more information, see Creating a Search Domain in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDomainRequest | ActionCreateDomainRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self,
        body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDomainErrorBody]:
        """Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be
        recovered. For more information, see Deleting a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDomainRequest | ActionDeleteDomainRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def describe_domains(
        self,
        body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainsErrorBody]:
        """Gets information about the search domains owned by this account. Can be limited to specific domains. Shows
        all domains by default. To get the number of searchable documents in a domain, use the console or submit a
        matchall request to your domain's search endpoint: q=matchall&amp;q.parser=structured&amp;size=0. For more
        information, see Getting Information about a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDomains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_domains_error_mapper,
            request_options=request_options,
        )

    def index_documents(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IndexDocumentsErrorBody]:
        """Tells the search domain to start indexing its documents using the latest indexing options. This operation
        must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IndexDocuments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=index_documents_error_mapper,
            request_options=request_options,
        )


class AsyncDomainsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain(
        self,
        body: ActionCreateDomainRequest | ActionCreateDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDomainErrorBody]:
        """Creates a new search domain. For more information, see Creating a Search Domain in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDomainRequest | ActionCreateDomainRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self,
        body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDomainErrorBody]:
        """Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be
        recovered. For more information, see Deleting a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDomainRequest | ActionDeleteDomainRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def describe_domains(
        self,
        body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainsErrorBody]:
        """Gets information about the search domains owned by this account. Can be limited to specific domains. Shows
        all domains by default. To get the number of searchable documents in a domain, use the console or submit a
        matchall request to your domain's search endpoint: q=matchall&amp;q.parser=structured&amp;size=0. For more
        information, see Getting Information about a Search Domain in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDomains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_domains_error_mapper,
            request_options=request_options,
        )

    async def index_documents(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IndexDocumentsErrorBody]:
        """Tells the search domain to start indexing its documents using the latest indexing options. This operation
        must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=IndexDocuments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=index_documents_error_mapper,
            request_options=request_options,
        )
