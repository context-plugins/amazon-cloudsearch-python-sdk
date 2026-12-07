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
from ..errors.define_index_field_error import DefineIndexFieldErrorBody, define_index_field_error_mapper
from ..errors.delete_index_field_error import DeleteIndexFieldErrorBody, delete_index_field_error_mapper
from ..errors.describe_index_fields_error import DescribeIndexFieldsErrorBody, describe_index_fields_error_mapper
from ..models.action_define_index_field_request import ActionDefineIndexFieldRequest, ActionDefineIndexFieldRequestDict
from ..models.action_delete_index_field_request import ActionDeleteIndexFieldRequest, ActionDeleteIndexFieldRequestDict
from ..models.action_describe_index_fields_request import (
    ActionDescribeIndexFieldsRequest,
    ActionDescribeIndexFieldsRequestDict,
)
from ..server.server import Server


class IndexFields:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndexFieldsWithRawResponse(client, server, auth)

    def define_index_field(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must
        specify the name of the domain you are configuring and an index field configuration. The index field
        configuration specifies a unique name, the index field type, and the options you want to configure for the
        field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration
        replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.define_index_field(body, request_options=request_options))

    def delete_index_field(
        self,
        body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an IndexField from the search domain. For more information, see Configuring Index Fields in the
        Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_index_field(body, request_options=request_options))

    def describe_index_fields(
        self,
        body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the index fields configured for the search domain. Can be limited to specific fields
        by name. By default, shows all fields and includes any pending changes to the configuration. Set the Deployed
        option to true to show the active configuration and exclude pending changes. For more information, see Getting
        Domain Information in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_index_fields(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IndexFieldsWithRawResponse:
        return self._with_raw_response


class AsyncIndexFields:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndexFieldsWithRawResponse(client, server, auth)

    async def define_index_field(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must
        specify the name of the domain you are configuring and an index field configuration. The index field
        configuration specifies a unique name, the index field type, and the options you want to configure for the
        field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration
        replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.define_index_field(body, request_options=request_options))

    async def delete_index_field(
        self,
        body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an IndexField from the search domain. For more information, see Configuring Index Fields in the
        Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_index_field(body, request_options=request_options))

    async def describe_index_fields(
        self,
        body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the index fields configured for the search domain. Can be limited to specific fields
        by name. By default, shows all fields and includes any pending changes to the configuration. Set the Deployed
        option to true to show the active configuration and exclude pending changes. For more information, see Getting
        Domain Information in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_index_fields(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIndexFieldsWithRawResponse:
        return self._with_raw_response


class IndexFieldsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def define_index_field(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineIndexFieldErrorBody]:
        """Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must
        specify the name of the domain you are configuring and an index field configuration. The index field
        configuration specifies a unique name, the index field type, and the options you want to configure for the
        field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration
        replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineIndexField"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=define_index_field_error_mapper,
            request_options=request_options,
        )

    def delete_index_field(
        self,
        body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIndexFieldErrorBody]:
        """Removes an IndexField from the search domain. For more information, see Configuring Index Fields in the
        Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIndexField"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_index_field_error_mapper,
            request_options=request_options,
        )

    def describe_index_fields(
        self,
        body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIndexFieldsErrorBody]:
        """Gets information about the index fields configured for the search domain. Can be limited to specific fields
        by name. By default, shows all fields and includes any pending changes to the configuration. Set the Deployed
        option to true to show the active configuration and exclude pending changes. For more information, see Getting
        Domain Information in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIndexFields"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_index_fields_error_mapper,
            request_options=request_options,
        )


class AsyncIndexFieldsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def define_index_field(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineIndexFieldErrorBody]:
        """Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must
        specify the name of the domain you are configuring and an index field configuration. The index field
        configuration specifies a unique name, the index field type, and the options you want to configure for the
        field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration
        replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineIndexField"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=define_index_field_error_mapper,
            request_options=request_options,
        )

    async def delete_index_field(
        self,
        body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIndexFieldErrorBody]:
        """Removes an IndexField from the search domain. For more information, see Configuring Index Fields in the
        Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIndexField"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_index_field_error_mapper,
            request_options=request_options,
        )

    async def describe_index_fields(
        self,
        body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIndexFieldsErrorBody]:
        """Gets information about the index fields configured for the search domain. Can be limited to specific fields
        by name. By default, shows all fields and includes any pending changes to the configuration. Set the Deployed
        option to true to show the active configuration and exclude pending changes. For more information, see Getting
        Domain Information in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIndexFields"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_index_fields_error_mapper,
            request_options=request_options,
        )
