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
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.build_suggesters_error import BuildSuggestersErrorBody, build_suggesters_error_mapper
from ..errors.define_analysis_scheme_error import DefineAnalysisSchemeErrorBody, define_analysis_scheme_error_mapper
from ..errors.define_expression_error import DefineExpressionErrorBody, define_expression_error_mapper
from ..errors.define_index_field2_error import DefineIndexField2ErrorBody, define_index_field2_error_mapper
from ..errors.define_suggester_error import DefineSuggesterErrorBody, define_suggester_error_mapper
from ..errors.delete_analysis_scheme_error import DeleteAnalysisSchemeErrorBody, delete_analysis_scheme_error_mapper
from ..errors.delete_expression_error import DeleteExpressionErrorBody, delete_expression_error_mapper
from ..errors.delete_suggester_error import DeleteSuggesterErrorBody, delete_suggester_error_mapper
from ..errors.describe_analysis_schemes_error import (
    DescribeAnalysisSchemesErrorBody,
    describe_analysis_schemes_error_mapper,
)
from ..errors.describe_availability_options_error import (
    DescribeAvailabilityOptionsErrorBody,
    describe_availability_options_error_mapper,
)
from ..errors.describe_domain_endpoint_options_error import (
    DescribeDomainEndpointOptionsErrorBody,
    describe_domain_endpoint_options_error_mapper,
)
from ..errors.describe_expressions_error import DescribeExpressionsErrorBody, describe_expressions_error_mapper
from ..errors.describe_scaling_parameters_error import (
    DescribeScalingParametersErrorBody,
    describe_scaling_parameters_error_mapper,
)
from ..errors.describe_service_access_policies_error import (
    DescribeServiceAccessPoliciesErrorBody,
    describe_service_access_policies_error_mapper,
)
from ..errors.describe_suggesters_error import DescribeSuggestersErrorBody, describe_suggesters_error_mapper
from ..errors.index_documents2_error import IndexDocuments2ErrorBody, index_documents2_error_mapper
from ..errors.list_domain_names_error import ListDomainNamesErrorBody, list_domain_names_error_mapper
from ..errors.search_error import SearchErrorBody, search_error_mapper
from ..errors.suggest_error import SuggestErrorBody, suggest_error_mapper
from ..errors.update_availability_options_error import (
    UpdateAvailabilityOptionsErrorBody,
    update_availability_options_error_mapper,
)
from ..errors.update_domain_endpoint_options_error import (
    UpdateDomainEndpointOptionsErrorBody,
    update_domain_endpoint_options_error_mapper,
)
from ..errors.update_scaling_parameters_error import (
    UpdateScalingParametersErrorBody,
    update_scaling_parameters_error_mapper,
)
from ..errors.update_service_access_policies_error import (
    UpdateServiceAccessPoliciesErrorBody,
    update_service_access_policies_error_mapper,
)
from ..errors.upload_documents_error import UploadDocumentsErrorBody, upload_documents_error_mapper
from ..models.action_build_suggesters_request import ActionBuildSuggestersRequest, ActionBuildSuggestersRequestDict
from ..models.action_define_analysis_scheme_request import (
    ActionDefineAnalysisSchemeRequest,
    ActionDefineAnalysisSchemeRequestDict,
)
from ..models.action_define_expression_request import ActionDefineExpressionRequest, ActionDefineExpressionRequestDict
from ..models.action_define_index_field_request import ActionDefineIndexFieldRequest, ActionDefineIndexFieldRequestDict
from ..models.action_define_suggester_request import ActionDefineSuggesterRequest, ActionDefineSuggesterRequestDict
from ..models.action_delete_analysis_scheme_request import (
    ActionDeleteAnalysisSchemeRequest,
    ActionDeleteAnalysisSchemeRequestDict,
)
from ..models.action_delete_expression_request import ActionDeleteExpressionRequest, ActionDeleteExpressionRequestDict
from ..models.action_delete_suggester_request import ActionDeleteSuggesterRequest, ActionDeleteSuggesterRequestDict
from ..models.action_describe_analysis_schemes_request import (
    ActionDescribeAnalysisSchemesRequest,
    ActionDescribeAnalysisSchemesRequestDict,
)
from ..models.action_describe_availability_options_request import (
    ActionDescribeAvailabilityOptionsRequest,
    ActionDescribeAvailabilityOptionsRequestDict,
)
from ..models.action_describe_domain_endpoint_options_request import (
    ActionDescribeDomainEndpointOptionsRequest,
    ActionDescribeDomainEndpointOptionsRequestDict,
)
from ..models.action_describe_expressions_request import (
    ActionDescribeExpressionsRequest,
    ActionDescribeExpressionsRequestDict,
)
from ..models.action_describe_scaling_parameters_request import (
    ActionDescribeScalingParametersRequest,
    ActionDescribeScalingParametersRequestDict,
)
from ..models.action_describe_service_access_policies_request import (
    ActionDescribeServiceAccessPoliciesRequest,
    ActionDescribeServiceAccessPoliciesRequestDict,
)
from ..models.action_describe_suggesters_request import (
    ActionDescribeSuggestersRequest,
    ActionDescribeSuggestersRequestDict,
)
from ..models.action_index_documents_request import ActionIndexDocumentsRequest, ActionIndexDocumentsRequestDict
from ..models.action_list_domain_names_request import ActionListDomainNamesRequest, ActionListDomainNamesRequestDict
from ..models.action_update_availability_options_request import (
    ActionUpdateAvailabilityOptionsRequest,
    ActionUpdateAvailabilityOptionsRequestDict,
)
from ..models.action_update_domain_endpoint_options_request import (
    ActionUpdateDomainEndpointOptionsRequest,
    ActionUpdateDomainEndpointOptionsRequestDict,
)
from ..models.action_update_scaling_parameters_request import (
    ActionUpdateScalingParametersRequest,
    ActionUpdateScalingParametersRequestDict,
)
from ..models.action_update_service_access_policies_request import (
    ActionUpdateServiceAccessPoliciesRequest,
    ActionUpdateServiceAccessPoliciesRequestDict,
)
from ..models.enums.content_type import ContentTypeOrStr
from ..models.enums.q_parser import QParserOrStr
from ..models.search_response import SearchResponse
from ..models.suggest_response import SuggestResponse
from ..models.upload_documents_response import UploadDocumentsResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def build_suggesters(
        self,
        body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Indexes the search suggestions. For more information, see Configuring Suggesters in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.build_suggesters(body, request_options=request_options))

    def define_analysis_scheme(
        self,
        body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an analysis scheme that can be applied to a text or text-array field to define language-specific
        text processing options. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.define_analysis_scheme(body, request_options=request_options))

    def define_expression(
        self,
        body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an Expression for the search domain. Used to create new expressions and modify existing ones. If
        the expression exists, the new configuration replaces the old one. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.define_expression(body, request_options=request_options))

    def define_index_field2(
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
        return unwrap(self._with_raw_response.define_index_field2(body, request_options=request_options))

    def define_suggester(
        self,
        body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures a suggester for a domain. A suggester enables you to display possible matches before users finish
        typing their queries. When you configure a suggester, you must specify the name of the text field you want to
        search for possible matches and a unique name for the suggester. For more information, see Getting Search
        Suggestions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.define_suggester(body, request_options=request_options))

    def delete_analysis_scheme(
        self,
        body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an analysis scheme. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_analysis_scheme(body, request_options=request_options))

    def delete_expression(
        self,
        body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an Expression from the search domain. For more information, see Configuring Expressions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_expression(body, request_options=request_options))

    def delete_suggester(
        self,
        body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_suggester(body, request_options=request_options))

    def describe_analysis_schemes(
        self,
        body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text
        processing options for a text field. Can be limited to specific analysis schemes by name. By default, shows all
        analysis schemes and includes any pending changes to the configuration. Set the Deployed option to true to show
        the active configuration and exclude pending changes. For more information, see Configuring Analysis Schemes in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_analysis_schemes(body, request_options=request_options))

    def describe_availability_options(
        self,
        body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the availability options configured for a domain. By default, shows the configuration with any pending
        changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; InvalidTypeException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_availability_options(body, request_options=request_options))

    def describe_domain_endpoint_options(
        self,
        body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; LimitExceededException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_domain_endpoint_options(body, request_options=request_options))

    def describe_expressions(
        self,
        body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By
        default, shows all expressions and includes any pending changes to the configuration. Set the Deployed option to
        true to show the active configuration and exclude pending changes. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_expressions(body, request_options=request_options))

    def describe_scaling_parameters(
        self,
        body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search
        instance type and replication count. For more information, see Configuring Scaling Options in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_scaling_parameters(body, request_options=request_options))

    def describe_service_access_policies(
        self,
        body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the access policies that control access to the domain's document and search endpoints.
        By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Configuring Access for a Search Domain in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_service_access_policies(body, request_options=request_options))

    def describe_suggesters(
        self,
        body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users
        finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and
        includes any pending changes to the configuration. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Getting Search Suggestions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_suggesters(body, request_options=request_options))

    def index_documents2(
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
        return unwrap(self._with_raw_response.index_documents2(body, request_options=request_options))

    def list_domain_names(
        self,
        body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all search domains owned by an account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_domain_names(body, request_options=request_options))

    def search(
        self,
        q: str,
        *,
        cursor: str | None = None,
        expr: str | None = None,
        facet: str | None = None,
        fq: str | None = None,
        highlight: str | None = None,
        partial: bool | None = None,
        q_options: str | None = None,
        q_parser: QParserOrStr | None = None,
        return_: str | None = None,
        size: int | None = None,
        sort: str | None = None,
        start: int | None = None,
        stats: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchResponse:
        """Retrieves a list of documents that match the specified search criteria. How you specify the search criteria
        depends on which query parser you use. Amazon CloudSearch supports four query parsers: simple: search all text
        and text-array fields for the specified string. Search for phrases, individual terms, and prefixes. structured:
        search specific fields, construct compound queries using Boolean operators, and use advanced features such as
        term boosting and proximity searching. lucene: specify search criteria using the Apache Lucene query parser
        syntax. dismax: specify search criteria using the simplified subset of the Apache Lucene query parser syntax
        defined by the DisMax query parser. For more information, see Searching Your Data in the Amazon CloudSearch
        Developer Guide. The endpoint for submitting Search requests is domain-specific. You submit search requests to a
        domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration
        service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console.

        Args:
            q: Specifies the search criteria for the request. How you specify the search criteria depends on the query
                parser used for the request and the parser options specified in the queryOptions parameter. By default,
                the simple query parser is used to process requests. To use the structured, lucene, or dismax query
                parser, you must also specify the queryParser parameter. For more information about specifying search
                criteria, see Searching Your Data in the Amazon CloudSearch Developer Guide.
            cursor: Retrieves a cursor value you can use to page through large result sets. Use the size parameter to
                control the number of hits to include in each response. You can specify either the cursor or start
                parameter in a request; they are mutually exclusive. To get the first cursor, set the cursor value to
                initial. In subsequent requests, specify the cursor value returned in the hits section of the response.
                For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.
            expr: Defines one or more numeric expressions that can be used to sort results or specify search or filter
                criteria. You can also specify expressions as return fields. You specify the expressions in JSON using
                the form {"EXPRESSIONNAME":"EXPRESSION"}. You can define and use multiple expressions in a search
                request. For example: {"expression1":"_score*rating", "expression2":"(1/rank)*year"} For information
                about the variables, operators, and functions you can use in expressions, see Writing Expressions in the
                Amazon CloudSearch Developer Guide.
            facet: Specifies one or more fields for which to get facet information, and options that control how the
                facet information is returned. Each specified field must be facet-enabled in the domain configuration.
                The fields and options are specified in JSON using the form
                {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify
                the following faceting options: buckets specifies an array of the facet values or ranges to count.
                Ranges are specified using the same syntax that you use to search for a range of values. For more
                information, see Searching for a Range
            fq: Specifies a structured query that filters the results of a search without affecting how the results are
                scored and sorted. You use filterQuery in conjunction with the query parameter to filter the documents
                that match the constraints specified in the query parameter. Specifying a filter controls only which
                matching documents are included in the results, it has no effect on how they are scored and sorted. The
                filterQuery parameter supports the full structured query syntax. For more information about using
                filters, see Filtering Matching Documents in the Amazon CloudSearch Developer Guide.
            highlight: Retrieves highlights for matches in the specified text or text-array fields. Each specified field
                must be highlight enabled in the domain configuration. The fields and options are specified in JSON
                using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}.
                You can specify the following highlight options: format: specifies the format of the data in the text
                field: text or html. When data is returned as HTML, all non-alphanumeric characters are encoded. The
                default is html. max_phrases: specifies the maximum number of occurrences of the search term(s)
            partial: Enables partial results to be returned if one or more index partitions are unavailable. When your
                search index is partitioned across multiple search instances, by default Amazon CloudSearch only returns
                results if every partition can be queried. This means that the failure of a single search instance can
                result in 5xx (internal server) errors. When you enable partial results, Amazon CloudSearch returns
                whatever results are available and includes the percentage of documents searched in the search results
                (percent-searched). This enables you to more gracefully degrade your users' search experien
            q_options: Configures options for the query parser specified in the queryParser parameter. You specify the
                options in JSON using the following form {"OPTION1":"VALUE1","OPTION2":VALUE2"..."OPTIONN":"VALUEN"}.
                The options you can configure vary according to which parser you use: defaultOperator: The default
                operator used to combine individual terms in the search string. For example: defaultOperator: 'or'. For
                the dismax parser, you specify a percentage that represents the percentage of terms in the search string
                (rounded down) that must match, rather than a default operator. A value of 0% is the equivalen
            q_parser: Specifies which query parser to use to process the request. If queryParser is not specified,
                Amazon CloudSearch uses the simple query parser. Amazon CloudSearch supports four query parsers: simple:
                perform simple searches of text and text-array fields. By default, the simple query parser searches all
                text and text-array fields. You can specify which fields to search by with the queryOptions parameter.
                If you prefix a search term with a plus sign (+) documents must contain the term to be considered a
                match. (This is the default, unless you configure the default operator with the queryOptions pa
            return_: Specifies the field and expression values to include in the response. Multiple fields or
                expressions are specified as a comma-separated list. By default, a search response includes all return
                enabled fields (_all_fields). To return only the document IDs for the matching documents, specify
                _no_fields. To retrieve the relevance score calculated for each document, specify _score.
            size: Specifies the maximum number of search hits to include in the response.
            sort: Specifies the fields or custom expressions to use to sort the search results. Multiple fields or
                expressions are specified as a comma-separated list. You must specify the sort direction (asc or desc)
                for each field; for example, year desc,title asc. To use a field to sort results, the field must be
                sort-enabled in the domain configuration. Array type fields cannot be used for sorting. If no sort
                parameter is specified, results are sorted by their default relevance scores in descending order: _score
                desc. You can also sort by document ID (_id asc) and version (_version desc). For more informati
            start: Specifies the offset of the first search hit you want to return. Note that the result set is
                zero-based; the first result is at index 0. You can specify either the start or cursor parameter in a
                request, they are mutually exclusive. For more information, see Paginating Results in the Amazon
                CloudSearch Developer Guide.
            stats: Specifies one or more fields for which to get statistics information. Each specified field must be
                facet-enabled in the domain configuration. The fields are specified in JSON using the form:
                {"FIELD-A":{},"FIELD-B":{}} There are currently no options supported for statistics.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SearchException ``error`` is ``SearchException | RawError``."""
        return unwrap(
            self._with_raw_response.search(
                q,
                cursor=cursor,
                expr=expr,
                facet=facet,
                fq=fq,
                highlight=highlight,
                partial=partial,
                q_options=q_options,
                q_parser=q_parser,
                return_=return_,
                size=size,
                sort=sort,
                start=start,
                stats=stats,
                request_options=request_options,
            ),
        )

    def suggest(
        self, q: str, suggester: str, *, size: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> SuggestResponse:
        """Retrieves autocomplete suggestions for a partial query string. You can use suggestions enable you to display
        likely matches before users finish typing. In Amazon CloudSearch, suggestions are based on the contents of a
        particular text field. When you request suggestions, Amazon CloudSearch finds all of the documents whose values
        in the suggester field start with the specified query string. The beginning of the field must match the query
        string to be considered a match. For more information about configuring suggesters and retrieving suggestions,
        see Getting Suggestions in the Amazon CloudSearch Developer Guide. The endpoint for submitting Suggest requests
        is domain-specific. You submit suggest requests to a domain's search endpoint. To get the search endpoint for
        your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are
        also displayed on the domain dashboard in the Amazon CloudSearch console.

        Args:
            q: Specifies the string for which you want to get suggestions.
            suggester: Specifies the name of the suggester to use to find suggested matches.
            size: Specifies the maximum number of suggestions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SearchException ``error`` is ``SearchException | RawError``."""
        return unwrap(self._with_raw_response.suggest(q, suggester, size=size, request_options=request_options))

    def update_availability_options(
        self,
        body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch
        domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a
        service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_availability_options(body, request_options=request_options))

    def update_domain_endpoint_options(
        self,
        body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_domain_endpoint_options(body, request_options=request_options))

    def update_scaling_parameters(
        self,
        body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance
        type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of
        data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is
        enabled, these values control the resources used per Availability Zone. For more information, see Configuring
        Scaling Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_scaling_parameters(body, request_options=request_options))

    def update_service_access_policies(
        self,
        body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the access rules that control access to the domain's document and search endpoints. For more
        information, see Configuring Access for an Amazon CloudSearch Domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_service_access_policies(body, request_options=request_options))

    def upload_documents(
        self,
        content_type: ContentTypeOrStr,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UploadDocumentsResponse:
        """Posts a batch of documents to a search domain for indexing. A document batch is a collection of add and
        delete operations that represent the documents you want to add, update, or delete from your domain. Batches can
        be described in either JSON or XML. Each item that you want Amazon CloudSearch to return as a search result
        (such as a product) is represented as a document. Every document has a unique ID and one or more fields that
        contain the data that you want to search and return in results. Individual documents cannot contain more than 1
        MB of data. The entire batch cannot exceed 5 MB. To get the best possible upload performance, group add and
        delete operations in batches that are close the 5 MB limit. Submitting a large volume of single-document batches
        can overload a domain's document service. The endpoint for submitting UploadDocuments requests is
        domain-specific. To get the document endpoint for your domain, use the Amazon CloudSearch configuration service
        DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console. For more information about formatting your data for Amazon CloudSearch, see Preparing Your
        Data in th

        Args:
            content_type: The format of the batch you are uploading. Amazon CloudSearch supports two document batch
                formats: application/json application/xml
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DocumentServiceException ``error`` is ``DocumentServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.upload_documents(content_type, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def build_suggesters(
        self,
        body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Indexes the search suggestions. For more information, see Configuring Suggesters in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.build_suggesters(body, request_options=request_options))

    async def define_analysis_scheme(
        self,
        body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an analysis scheme that can be applied to a text or text-array field to define language-specific
        text processing options. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.define_analysis_scheme(body, request_options=request_options))

    async def define_expression(
        self,
        body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures an Expression for the search domain. Used to create new expressions and modify existing ones. If
        the expression exists, the new configuration replaces the old one. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.define_expression(body, request_options=request_options))

    async def define_index_field2(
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
        return unwrap(await self._with_raw_response.define_index_field2(body, request_options=request_options))

    async def define_suggester(
        self,
        body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures a suggester for a domain. A suggester enables you to display possible matches before users finish
        typing their queries. When you configure a suggester, you must specify the name of the text field you want to
        search for possible matches and a unique name for the suggester. For more information, see Getting Search
        Suggestions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.define_suggester(body, request_options=request_options))

    async def delete_analysis_scheme(
        self,
        body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an analysis scheme. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_analysis_scheme(body, request_options=request_options))

    async def delete_expression(
        self,
        body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an Expression from the search domain. For more information, see Configuring Expressions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_expression(body, request_options=request_options))

    async def delete_suggester(
        self,
        body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_suggester(body, request_options=request_options))

    async def describe_analysis_schemes(
        self,
        body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text
        processing options for a text field. Can be limited to specific analysis schemes by name. By default, shows all
        analysis schemes and includes any pending changes to the configuration. Set the Deployed option to true to show
        the active configuration and exclude pending changes. For more information, see Configuring Analysis Schemes in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_analysis_schemes(body, request_options=request_options))

    async def describe_availability_options(
        self,
        body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the availability options configured for a domain. By default, shows the configuration with any pending
        changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; InvalidTypeException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_availability_options(body, request_options=request_options)
        )

    async def describe_domain_endpoint_options(
        self,
        body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; LimitExceededException; ResourceNotFoundException
                InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_endpoint_options(body, request_options=request_options)
        )

    async def describe_expressions(
        self,
        body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By
        default, shows all expressions and includes any pending changes to the configuration. Set the Deployed option to
        true to show the active configuration and exclude pending changes. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_expressions(body, request_options=request_options))

    async def describe_scaling_parameters(
        self,
        body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search
        instance type and replication count. For more information, see Configuring Scaling Options in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_scaling_parameters(body, request_options=request_options))

    async def describe_service_access_policies(
        self,
        body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the access policies that control access to the domain's document and search endpoints.
        By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Configuring Access for a Search Domain in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_service_access_policies(body, request_options=request_options)
        )

    async def describe_suggesters(
        self,
        body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users
        finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and
        includes any pending changes to the configuration. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Getting Search Suggestions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException InternalException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_suggesters(body, request_options=request_options))

    async def index_documents2(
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
        return unwrap(await self._with_raw_response.index_documents2(body, request_options=request_options))

    async def list_domain_names(
        self,
        body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all search domains owned by an account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_domain_names(body, request_options=request_options))

    async def search(
        self,
        q: str,
        *,
        cursor: str | None = None,
        expr: str | None = None,
        facet: str | None = None,
        fq: str | None = None,
        highlight: str | None = None,
        partial: bool | None = None,
        q_options: str | None = None,
        q_parser: QParserOrStr | None = None,
        return_: str | None = None,
        size: int | None = None,
        sort: str | None = None,
        start: int | None = None,
        stats: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchResponse:
        """Retrieves a list of documents that match the specified search criteria. How you specify the search criteria
        depends on which query parser you use. Amazon CloudSearch supports four query parsers: simple: search all text
        and text-array fields for the specified string. Search for phrases, individual terms, and prefixes. structured:
        search specific fields, construct compound queries using Boolean operators, and use advanced features such as
        term boosting and proximity searching. lucene: specify search criteria using the Apache Lucene query parser
        syntax. dismax: specify search criteria using the simplified subset of the Apache Lucene query parser syntax
        defined by the DisMax query parser. For more information, see Searching Your Data in the Amazon CloudSearch
        Developer Guide. The endpoint for submitting Search requests is domain-specific. You submit search requests to a
        domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration
        service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console.

        Args:
            q: Specifies the search criteria for the request. How you specify the search criteria depends on the query
                parser used for the request and the parser options specified in the queryOptions parameter. By default,
                the simple query parser is used to process requests. To use the structured, lucene, or dismax query
                parser, you must also specify the queryParser parameter. For more information about specifying search
                criteria, see Searching Your Data in the Amazon CloudSearch Developer Guide.
            cursor: Retrieves a cursor value you can use to page through large result sets. Use the size parameter to
                control the number of hits to include in each response. You can specify either the cursor or start
                parameter in a request; they are mutually exclusive. To get the first cursor, set the cursor value to
                initial. In subsequent requests, specify the cursor value returned in the hits section of the response.
                For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.
            expr: Defines one or more numeric expressions that can be used to sort results or specify search or filter
                criteria. You can also specify expressions as return fields. You specify the expressions in JSON using
                the form {"EXPRESSIONNAME":"EXPRESSION"}. You can define and use multiple expressions in a search
                request. For example: {"expression1":"_score*rating", "expression2":"(1/rank)*year"} For information
                about the variables, operators, and functions you can use in expressions, see Writing Expressions in the
                Amazon CloudSearch Developer Guide.
            facet: Specifies one or more fields for which to get facet information, and options that control how the
                facet information is returned. Each specified field must be facet-enabled in the domain configuration.
                The fields and options are specified in JSON using the form
                {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify
                the following faceting options: buckets specifies an array of the facet values or ranges to count.
                Ranges are specified using the same syntax that you use to search for a range of values. For more
                information, see Searching for a Range
            fq: Specifies a structured query that filters the results of a search without affecting how the results are
                scored and sorted. You use filterQuery in conjunction with the query parameter to filter the documents
                that match the constraints specified in the query parameter. Specifying a filter controls only which
                matching documents are included in the results, it has no effect on how they are scored and sorted. The
                filterQuery parameter supports the full structured query syntax. For more information about using
                filters, see Filtering Matching Documents in the Amazon CloudSearch Developer Guide.
            highlight: Retrieves highlights for matches in the specified text or text-array fields. Each specified field
                must be highlight enabled in the domain configuration. The fields and options are specified in JSON
                using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}.
                You can specify the following highlight options: format: specifies the format of the data in the text
                field: text or html. When data is returned as HTML, all non-alphanumeric characters are encoded. The
                default is html. max_phrases: specifies the maximum number of occurrences of the search term(s)
            partial: Enables partial results to be returned if one or more index partitions are unavailable. When your
                search index is partitioned across multiple search instances, by default Amazon CloudSearch only returns
                results if every partition can be queried. This means that the failure of a single search instance can
                result in 5xx (internal server) errors. When you enable partial results, Amazon CloudSearch returns
                whatever results are available and includes the percentage of documents searched in the search results
                (percent-searched). This enables you to more gracefully degrade your users' search experien
            q_options: Configures options for the query parser specified in the queryParser parameter. You specify the
                options in JSON using the following form {"OPTION1":"VALUE1","OPTION2":VALUE2"..."OPTIONN":"VALUEN"}.
                The options you can configure vary according to which parser you use: defaultOperator: The default
                operator used to combine individual terms in the search string. For example: defaultOperator: 'or'. For
                the dismax parser, you specify a percentage that represents the percentage of terms in the search string
                (rounded down) that must match, rather than a default operator. A value of 0% is the equivalen
            q_parser: Specifies which query parser to use to process the request. If queryParser is not specified,
                Amazon CloudSearch uses the simple query parser. Amazon CloudSearch supports four query parsers: simple:
                perform simple searches of text and text-array fields. By default, the simple query parser searches all
                text and text-array fields. You can specify which fields to search by with the queryOptions parameter.
                If you prefix a search term with a plus sign (+) documents must contain the term to be considered a
                match. (This is the default, unless you configure the default operator with the queryOptions pa
            return_: Specifies the field and expression values to include in the response. Multiple fields or
                expressions are specified as a comma-separated list. By default, a search response includes all return
                enabled fields (_all_fields). To return only the document IDs for the matching documents, specify
                _no_fields. To retrieve the relevance score calculated for each document, specify _score.
            size: Specifies the maximum number of search hits to include in the response.
            sort: Specifies the fields or custom expressions to use to sort the search results. Multiple fields or
                expressions are specified as a comma-separated list. You must specify the sort direction (asc or desc)
                for each field; for example, year desc,title asc. To use a field to sort results, the field must be
                sort-enabled in the domain configuration. Array type fields cannot be used for sorting. If no sort
                parameter is specified, results are sorted by their default relevance scores in descending order: _score
                desc. You can also sort by document ID (_id asc) and version (_version desc). For more informati
            start: Specifies the offset of the first search hit you want to return. Note that the result set is
                zero-based; the first result is at index 0. You can specify either the start or cursor parameter in a
                request, they are mutually exclusive. For more information, see Paginating Results in the Amazon
                CloudSearch Developer Guide.
            stats: Specifies one or more fields for which to get statistics information. Each specified field must be
                facet-enabled in the domain configuration. The fields are specified in JSON using the form:
                {"FIELD-A":{},"FIELD-B":{}} There are currently no options supported for statistics.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SearchException ``error`` is ``SearchException | RawError``."""
        return unwrap(
            await self._with_raw_response.search(
                q,
                cursor=cursor,
                expr=expr,
                facet=facet,
                fq=fq,
                highlight=highlight,
                partial=partial,
                q_options=q_options,
                q_parser=q_parser,
                return_=return_,
                size=size,
                sort=sort,
                start=start,
                stats=stats,
                request_options=request_options,
            ),
        )

    async def suggest(
        self,
        q: str,
        suggester: str,
        *,
        size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SuggestResponse:
        """Retrieves autocomplete suggestions for a partial query string. You can use suggestions enable you to display
        likely matches before users finish typing. In Amazon CloudSearch, suggestions are based on the contents of a
        particular text field. When you request suggestions, Amazon CloudSearch finds all of the documents whose values
        in the suggester field start with the specified query string. The beginning of the field must match the query
        string to be considered a match. For more information about configuring suggesters and retrieving suggestions,
        see Getting Suggestions in the Amazon CloudSearch Developer Guide. The endpoint for submitting Suggest requests
        is domain-specific. You submit suggest requests to a domain's search endpoint. To get the search endpoint for
        your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are
        also displayed on the domain dashboard in the Amazon CloudSearch console.

        Args:
            q: Specifies the string for which you want to get suggestions.
            suggester: Specifies the name of the suggester to use to find suggested matches.
            size: Specifies the maximum number of suggestions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SearchException ``error`` is ``SearchException | RawError``."""
        return unwrap(await self._with_raw_response.suggest(q, suggester, size=size, request_options=request_options))

    async def update_availability_options(
        self,
        body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch
        domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a
        service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_availability_options(body, request_options=request_options))

    async def update_domain_endpoint_options(
        self,
        body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_domain_endpoint_options(body, request_options=request_options)
        )

    async def update_scaling_parameters(
        self,
        body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance
        type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of
        data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is
        enabled, these values control the resources used per Availability Zone. For more information, see Configuring
        Scaling Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_scaling_parameters(body, request_options=request_options))

    async def update_service_access_policies(
        self,
        body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the access rules that control access to the domain's document and search endpoints. For more
        information, see Configuring Access for an Amazon CloudSearch Domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_service_access_policies(body, request_options=request_options)
        )

    async def upload_documents(
        self,
        content_type: ContentTypeOrStr,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UploadDocumentsResponse:
        """Posts a batch of documents to a search domain for indexing. A document batch is a collection of add and
        delete operations that represent the documents you want to add, update, or delete from your domain. Batches can
        be described in either JSON or XML. Each item that you want Amazon CloudSearch to return as a search result
        (such as a product) is represented as a document. Every document has a unique ID and one or more fields that
        contain the data that you want to search and return in results. Individual documents cannot contain more than 1
        MB of data. The entire batch cannot exceed 5 MB. To get the best possible upload performance, group add and
        delete operations in batches that are close the 5 MB limit. Submitting a large volume of single-document batches
        can overload a domain's document service. The endpoint for submitting UploadDocuments requests is
        domain-specific. To get the document endpoint for your domain, use the Amazon CloudSearch configuration service
        DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console. For more information about formatting your data for Amazon CloudSearch, see Preparing Your
        Data in th

        Args:
            content_type: The format of the batch you are uploading. Amazon CloudSearch supports two document batch
                formats: application/json application/xml
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DocumentServiceException ``error`` is ``DocumentServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.upload_documents(content_type, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def build_suggesters(
        self,
        body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BuildSuggestersErrorBody]:
        """Indexes the search suggestions. For more information, see Configuring Suggesters in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BuildSuggesters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=build_suggesters_error_mapper,
            request_options=request_options,
        )

    def define_analysis_scheme(
        self,
        body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineAnalysisSchemeErrorBody]:
        """Configures an analysis scheme that can be applied to a text or text-array field to define language-specific
        text processing options. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineAnalysisScheme"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=define_analysis_scheme_error_mapper,
            request_options=request_options,
        )

    def define_expression(
        self,
        body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineExpressionErrorBody]:
        """Configures an Expression for the search domain. Used to create new expressions and modify existing ones. If
        the expression exists, the new configuration replaces the old one. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineExpression"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineExpressionRequest | ActionDefineExpressionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=define_expression_error_mapper,
            request_options=request_options,
        )

    def define_index_field2(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineIndexField2ErrorBody]:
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
            error_mapper=define_index_field2_error_mapper,
            request_options=request_options,
        )

    def define_suggester(
        self,
        body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineSuggesterErrorBody]:
        """Configures a suggester for a domain. A suggester enables you to display possible matches before users finish
        typing their queries. When you configure a suggester, you must specify the name of the text field you want to
        search for possible matches and a unique name for the suggester. For more information, see Getting Search
        Suggestions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineSuggester"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=define_suggester_error_mapper,
            request_options=request_options,
        )

    def delete_analysis_scheme(
        self,
        body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnalysisSchemeErrorBody]:
        """Deletes an analysis scheme. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAnalysisScheme"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_analysis_scheme_error_mapper,
            request_options=request_options,
        )

    def delete_expression(
        self,
        body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExpressionErrorBody]:
        """Removes an Expression from the search domain. For more information, see Configuring Expressions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteExpression"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_expression_error_mapper,
            request_options=request_options,
        )

    def delete_suggester(
        self,
        body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSuggesterErrorBody]:
        """Deletes a suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSuggester"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_suggester_error_mapper,
            request_options=request_options,
        )

    def describe_analysis_schemes(
        self,
        body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAnalysisSchemesErrorBody]:
        """Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text
        processing options for a text field. Can be limited to specific analysis schemes by name. By default, shows all
        analysis schemes and includes any pending changes to the configuration. Set the Deployed option to true to show
        the active configuration and exclude pending changes. For more information, see Configuring Analysis Schemes in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAnalysisSchemes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_analysis_schemes_error_mapper,
            request_options=request_options,
        )

    def describe_availability_options(
        self,
        body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAvailabilityOptionsErrorBody]:
        """Gets the availability options configured for a domain. By default, shows the configuration with any pending
        changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAvailabilityOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_availability_options_error_mapper,
            request_options=request_options,
        )

    def describe_domain_endpoint_options(
        self,
        body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainEndpointOptionsErrorBody]:
        """Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDomainEndpointOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_domain_endpoint_options_error_mapper,
            request_options=request_options,
        )

    def describe_expressions(
        self,
        body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExpressionsErrorBody]:
        """Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By
        default, shows all expressions and includes any pending changes to the configuration. Set the Deployed option to
        true to show the active configuration and exclude pending changes. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeExpressions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_expressions_error_mapper,
            request_options=request_options,
        )

    def describe_scaling_parameters(
        self,
        body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingParametersErrorBody]:
        """Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search
        instance type and replication count. For more information, see Configuring Scaling Options in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_scaling_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_service_access_policies(
        self,
        body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceAccessPoliciesErrorBody]:
        """Gets information about the access policies that control access to the domain's document and search endpoints.
        By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Configuring Access for a Search Domain in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServiceAccessPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_service_access_policies_error_mapper,
            request_options=request_options,
        )

    def describe_suggesters(
        self,
        body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSuggestersErrorBody]:
        """Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users
        finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and
        includes any pending changes to the configuration. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Getting Search Suggestions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSuggesters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_suggesters_error_mapper,
            request_options=request_options,
        )

    def index_documents2(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IndexDocuments2ErrorBody]:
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
            error_mapper=index_documents2_error_mapper,
            request_options=request_options,
        )

    def list_domain_names(
        self,
        body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDomainNamesErrorBody]:
        """Lists all search domains owned by an account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListDomainNames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListDomainNamesRequest | ActionListDomainNamesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_domain_names_error_mapper,
            request_options=request_options,
        )

    def search(
        self,
        q: str,
        *,
        cursor: str | None = None,
        expr: str | None = None,
        facet: str | None = None,
        fq: str | None = None,
        highlight: str | None = None,
        partial: bool | None = None,
        q_options: str | None = None,
        q_parser: QParserOrStr | None = None,
        return_: str | None = None,
        size: int | None = None,
        sort: str | None = None,
        start: int | None = None,
        stats: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchResponse, SearchErrorBody]:
        """Retrieves a list of documents that match the specified search criteria. How you specify the search criteria
        depends on which query parser you use. Amazon CloudSearch supports four query parsers: simple: search all text
        and text-array fields for the specified string. Search for phrases, individual terms, and prefixes. structured:
        search specific fields, construct compound queries using Boolean operators, and use advanced features such as
        term boosting and proximity searching. lucene: specify search criteria using the Apache Lucene query parser
        syntax. dismax: specify search criteria using the simplified subset of the Apache Lucene query parser syntax
        defined by the DisMax query parser. For more information, see Searching Your Data in the Amazon CloudSearch
        Developer Guide. The endpoint for submitting Search requests is domain-specific. You submit search requests to a
        domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration
        service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console.

        Args:
            q: Specifies the search criteria for the request. How you specify the search criteria depends on the query
                parser used for the request and the parser options specified in the queryOptions parameter. By default,
                the simple query parser is used to process requests. To use the structured, lucene, or dismax query
                parser, you must also specify the queryParser parameter. For more information about specifying search
                criteria, see Searching Your Data in the Amazon CloudSearch Developer Guide.
            cursor: Retrieves a cursor value you can use to page through large result sets. Use the size parameter to
                control the number of hits to include in each response. You can specify either the cursor or start
                parameter in a request; they are mutually exclusive. To get the first cursor, set the cursor value to
                initial. In subsequent requests, specify the cursor value returned in the hits section of the response.
                For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.
            expr: Defines one or more numeric expressions that can be used to sort results or specify search or filter
                criteria. You can also specify expressions as return fields. You specify the expressions in JSON using
                the form {"EXPRESSIONNAME":"EXPRESSION"}. You can define and use multiple expressions in a search
                request. For example: {"expression1":"_score*rating", "expression2":"(1/rank)*year"} For information
                about the variables, operators, and functions you can use in expressions, see Writing Expressions in the
                Amazon CloudSearch Developer Guide.
            facet: Specifies one or more fields for which to get facet information, and options that control how the
                facet information is returned. Each specified field must be facet-enabled in the domain configuration.
                The fields and options are specified in JSON using the form
                {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify
                the following faceting options: buckets specifies an array of the facet values or ranges to count.
                Ranges are specified using the same syntax that you use to search for a range of values. For more
                information, see Searching for a Range
            fq: Specifies a structured query that filters the results of a search without affecting how the results are
                scored and sorted. You use filterQuery in conjunction with the query parameter to filter the documents
                that match the constraints specified in the query parameter. Specifying a filter controls only which
                matching documents are included in the results, it has no effect on how they are scored and sorted. The
                filterQuery parameter supports the full structured query syntax. For more information about using
                filters, see Filtering Matching Documents in the Amazon CloudSearch Developer Guide.
            highlight: Retrieves highlights for matches in the specified text or text-array fields. Each specified field
                must be highlight enabled in the domain configuration. The fields and options are specified in JSON
                using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}.
                You can specify the following highlight options: format: specifies the format of the data in the text
                field: text or html. When data is returned as HTML, all non-alphanumeric characters are encoded. The
                default is html. max_phrases: specifies the maximum number of occurrences of the search term(s)
            partial: Enables partial results to be returned if one or more index partitions are unavailable. When your
                search index is partitioned across multiple search instances, by default Amazon CloudSearch only returns
                results if every partition can be queried. This means that the failure of a single search instance can
                result in 5xx (internal server) errors. When you enable partial results, Amazon CloudSearch returns
                whatever results are available and includes the percentage of documents searched in the search results
                (percent-searched). This enables you to more gracefully degrade your users' search experien
            q_options: Configures options for the query parser specified in the queryParser parameter. You specify the
                options in JSON using the following form {"OPTION1":"VALUE1","OPTION2":VALUE2"..."OPTIONN":"VALUEN"}.
                The options you can configure vary according to which parser you use: defaultOperator: The default
                operator used to combine individual terms in the search string. For example: defaultOperator: 'or'. For
                the dismax parser, you specify a percentage that represents the percentage of terms in the search string
                (rounded down) that must match, rather than a default operator. A value of 0% is the equivalen
            q_parser: Specifies which query parser to use to process the request. If queryParser is not specified,
                Amazon CloudSearch uses the simple query parser. Amazon CloudSearch supports four query parsers: simple:
                perform simple searches of text and text-array fields. By default, the simple query parser searches all
                text and text-array fields. You can specify which fields to search by with the queryOptions parameter.
                If you prefix a search term with a plus sign (+) documents must contain the term to be considered a
                match. (This is the default, unless you configure the default operator with the queryOptions pa
            return_: Specifies the field and expression values to include in the response. Multiple fields or
                expressions are specified as a comma-separated list. By default, a search response includes all return
                enabled fields (_all_fields). To return only the document IDs for the matching documents, specify
                _no_fields. To retrieve the relevance score calculated for each document, specify _score.
            size: Specifies the maximum number of search hits to include in the response.
            sort: Specifies the fields or custom expressions to use to sort the search results. Multiple fields or
                expressions are specified as a comma-separated list. You must specify the sort direction (asc or desc)
                for each field; for example, year desc,title asc. To use a field to sort results, the field must be
                sort-enabled in the domain configuration. Array type fields cannot be used for sorting. If no sort
                parameter is specified, results are sorted by their default relevance scores in descending order: _score
                desc. You can also sort by document ID (_id asc) and version (_version desc). For more informati
            start: Specifies the offset of the first search hit you want to return. Note that the result set is
                zero-based; the first result is at index 0. You can specify either the start or cursor parameter in a
                request, they are mutually exclusive. For more information, see Paginating Results in the Amazon
                CloudSearch Developer Guide.
            stats: Specifies one or more fields for which to get statistics information. Each specified field must be
                facet-enabled in the domain configuration. The fields are specified in JSON using the form:
                {"FIELD-A":{},"FIELD-B":{}} There are currently no options supported for statistics.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/2013-01-01/search?format=sdk&pretty=true"),
            query_params=[
                param[str]("q", q),
                param[str | None]("cursor", cursor),
                param[str | None]("expr", expr),
                param[str | None]("facet", facet),
                param[str | None]("fq", fq),
                param[str | None]("highlight", highlight),
                param[bool | None]("partial", partial),
                param[str | None]("q.options", q_options),
                param[QParserOrStr | None]("q.parser", q_parser),
                param[str | None]("return", return_),
                param[int | None]("size", size),
                param[str | None]("sort", sort),
                param[int | None]("start", start),
                param[str | None]("stats", stats),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchResponse],
            error_mapper=search_error_mapper,
            request_options=request_options,
        )

    def suggest(
        self, q: str, suggester: str, *, size: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SuggestResponse, SuggestErrorBody]:
        """Retrieves autocomplete suggestions for a partial query string. You can use suggestions enable you to display
        likely matches before users finish typing. In Amazon CloudSearch, suggestions are based on the contents of a
        particular text field. When you request suggestions, Amazon CloudSearch finds all of the documents whose values
        in the suggester field start with the specified query string. The beginning of the field must match the query
        string to be considered a match. For more information about configuring suggesters and retrieving suggestions,
        see Getting Suggestions in the Amazon CloudSearch Developer Guide. The endpoint for submitting Suggest requests
        is domain-specific. You submit suggest requests to a domain's search endpoint. To get the search endpoint for
        your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are
        also displayed on the domain dashboard in the Amazon CloudSearch console.

        Args:
            q: Specifies the string for which you want to get suggestions.
            suggester: Specifies the name of the suggester to use to find suggested matches.
            size: Specifies the maximum number of suggestions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/2013-01-01/suggest?format=sdk&pretty=true"),
            query_params=[param[str]("q", q), param[str]("suggester", suggester), param[int | None]("size", size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SuggestResponse],
            error_mapper=suggest_error_mapper,
            request_options=request_options,
        )

    def update_availability_options(
        self,
        body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAvailabilityOptionsErrorBody]:
        """Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch
        domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a
        service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAvailabilityOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_availability_options_error_mapper,
            request_options=request_options,
        )

    def update_domain_endpoint_options(
        self,
        body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDomainEndpointOptionsErrorBody]:
        """Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateDomainEndpointOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_domain_endpoint_options_error_mapper,
            request_options=request_options,
        )

    def update_scaling_parameters(
        self,
        body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateScalingParametersErrorBody]:
        """Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance
        type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of
        data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is
        enabled, these values control the resources used per Availability Zone. For more information, see Configuring
        Scaling Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateScalingParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_scaling_parameters_error_mapper,
            request_options=request_options,
        )

    def update_service_access_policies(
        self,
        body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServiceAccessPoliciesErrorBody]:
        """Configures the access rules that control access to the domain's document and search endpoints. For more
        information, see Configuring Access for an Amazon CloudSearch Domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateServiceAccessPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_service_access_policies_error_mapper,
            request_options=request_options,
        )

    def upload_documents(
        self,
        content_type: ContentTypeOrStr,
        *,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UploadDocumentsResponse, UploadDocumentsErrorBody]:
        """Posts a batch of documents to a search domain for indexing. A document batch is a collection of add and
        delete operations that represent the documents you want to add, update, or delete from your domain. Batches can
        be described in either JSON or XML. Each item that you want Amazon CloudSearch to return as a search result
        (such as a product) is represented as a document. Every document has a unique ID and one or more fields that
        contain the data that you want to search and return in results. Individual documents cannot contain more than 1
        MB of data. The entire batch cannot exceed 5 MB. To get the best possible upload performance, group add and
        delete operations in batches that are close the 5 MB limit. Submitting a large volume of single-document batches
        can overload a domain's document service. The endpoint for submitting UploadDocuments requests is
        domain-specific. To get the document endpoint for your domain, use the Amazon CloudSearch configuration service
        DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console. For more information about formatting your data for Amazon CloudSearch, see Preparing Your
        Data in th

        Args:
            content_type: The format of the batch you are uploading. Amazon CloudSearch supports two document batch
                formats: application/json application/xml
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/2013-01-01/documents/batch?format=sdk"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UploadDocumentsResponse],
            error_mapper=upload_documents_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def build_suggesters(
        self,
        body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BuildSuggestersErrorBody]:
        """Indexes the search suggestions. For more information, see Configuring Suggesters in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=BuildSuggesters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=build_suggesters_error_mapper,
            request_options=request_options,
        )

    async def define_analysis_scheme(
        self,
        body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineAnalysisSchemeErrorBody]:
        """Configures an analysis scheme that can be applied to a text or text-array field to define language-specific
        text processing options. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineAnalysisScheme"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=define_analysis_scheme_error_mapper,
            request_options=request_options,
        )

    async def define_expression(
        self,
        body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineExpressionErrorBody]:
        """Configures an Expression for the search domain. Used to create new expressions and modify existing ones. If
        the expression exists, the new configuration replaces the old one. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineExpression"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineExpressionRequest | ActionDefineExpressionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=define_expression_error_mapper,
            request_options=request_options,
        )

    async def define_index_field2(
        self,
        body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineIndexField2ErrorBody]:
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
            error_mapper=define_index_field2_error_mapper,
            request_options=request_options,
        )

    async def define_suggester(
        self,
        body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DefineSuggesterErrorBody]:
        """Configures a suggester for a domain. A suggester enables you to display possible matches before users finish
        typing their queries. When you configure a suggester, you must specify the name of the text field you want to
        search for possible matches and a unique name for the suggester. For more information, see Getting Search
        Suggestions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DefineSuggester"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=define_suggester_error_mapper,
            request_options=request_options,
        )

    async def delete_analysis_scheme(
        self,
        body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnalysisSchemeErrorBody]:
        """Deletes an analysis scheme. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch
        Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAnalysisScheme"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_analysis_scheme_error_mapper,
            request_options=request_options,
        )

    async def delete_expression(
        self,
        body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExpressionErrorBody]:
        """Removes an Expression from the search domain. For more information, see Configuring Expressions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteExpression"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_expression_error_mapper,
            request_options=request_options,
        )

    async def delete_suggester(
        self,
        body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSuggesterErrorBody]:
        """Deletes a suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSuggester"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_suggester_error_mapper,
            request_options=request_options,
        )

    async def describe_analysis_schemes(
        self,
        body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAnalysisSchemesErrorBody]:
        """Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text
        processing options for a text field. Can be limited to specific analysis schemes by name. By default, shows all
        analysis schemes and includes any pending changes to the configuration. Set the Deployed option to true to show
        the active configuration and exclude pending changes. For more information, see Configuring Analysis Schemes in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAnalysisSchemes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_analysis_schemes_error_mapper,
            request_options=request_options,
        )

    async def describe_availability_options(
        self,
        body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAvailabilityOptionsErrorBody]:
        """Gets the availability options configured for a domain. By default, shows the configuration with any pending
        changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAvailabilityOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_availability_options_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_endpoint_options(
        self,
        body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDomainEndpointOptionsErrorBody]:
        """Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDomainEndpointOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_domain_endpoint_options_error_mapper,
            request_options=request_options,
        )

    async def describe_expressions(
        self,
        body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExpressionsErrorBody]:
        """Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By
        default, shows all expressions and includes any pending changes to the configuration. Set the Deployed option to
        true to show the active configuration and exclude pending changes. For more information, see Configuring
        Expressions in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeExpressions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_expressions_error_mapper,
            request_options=request_options,
        )

    async def describe_scaling_parameters(
        self,
        body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeScalingParametersErrorBody]:
        """Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search
        instance type and replication count. For more information, see Configuring Scaling Options in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeScalingParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_scaling_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_service_access_policies(
        self,
        body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeServiceAccessPoliciesErrorBody]:
        """Gets information about the access policies that control access to the domain's document and search endpoints.
        By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Configuring Access for a Search Domain in
        the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeServiceAccessPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_service_access_policies_error_mapper,
            request_options=request_options,
        )

    async def describe_suggesters(
        self,
        body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSuggestersErrorBody]:
        """Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users
        finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and
        includes any pending changes to the configuration. Set the Deployed option to true to show the active
        configuration and exclude pending changes. For more information, see Getting Search Suggestions in the Amazon
        CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSuggesters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_suggesters_error_mapper,
            request_options=request_options,
        )

    async def index_documents2(
        self,
        body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IndexDocuments2ErrorBody]:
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
            error_mapper=index_documents2_error_mapper,
            request_options=request_options,
        )

    async def list_domain_names(
        self,
        body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDomainNamesErrorBody]:
        """Lists all search domains owned by an account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListDomainNames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListDomainNamesRequest | ActionListDomainNamesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_domain_names_error_mapper,
            request_options=request_options,
        )

    async def search(
        self,
        q: str,
        *,
        cursor: str | None = None,
        expr: str | None = None,
        facet: str | None = None,
        fq: str | None = None,
        highlight: str | None = None,
        partial: bool | None = None,
        q_options: str | None = None,
        q_parser: QParserOrStr | None = None,
        return_: str | None = None,
        size: int | None = None,
        sort: str | None = None,
        start: int | None = None,
        stats: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchResponse, SearchErrorBody]:
        """Retrieves a list of documents that match the specified search criteria. How you specify the search criteria
        depends on which query parser you use. Amazon CloudSearch supports four query parsers: simple: search all text
        and text-array fields for the specified string. Search for phrases, individual terms, and prefixes. structured:
        search specific fields, construct compound queries using Boolean operators, and use advanced features such as
        term boosting and proximity searching. lucene: specify search criteria using the Apache Lucene query parser
        syntax. dismax: specify search criteria using the simplified subset of the Apache Lucene query parser syntax
        defined by the DisMax query parser. For more information, see Searching Your Data in the Amazon CloudSearch
        Developer Guide. The endpoint for submitting Search requests is domain-specific. You submit search requests to a
        domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration
        service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console.

        Args:
            q: Specifies the search criteria for the request. How you specify the search criteria depends on the query
                parser used for the request and the parser options specified in the queryOptions parameter. By default,
                the simple query parser is used to process requests. To use the structured, lucene, or dismax query
                parser, you must also specify the queryParser parameter. For more information about specifying search
                criteria, see Searching Your Data in the Amazon CloudSearch Developer Guide.
            cursor: Retrieves a cursor value you can use to page through large result sets. Use the size parameter to
                control the number of hits to include in each response. You can specify either the cursor or start
                parameter in a request; they are mutually exclusive. To get the first cursor, set the cursor value to
                initial. In subsequent requests, specify the cursor value returned in the hits section of the response.
                For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.
            expr: Defines one or more numeric expressions that can be used to sort results or specify search or filter
                criteria. You can also specify expressions as return fields. You specify the expressions in JSON using
                the form {"EXPRESSIONNAME":"EXPRESSION"}. You can define and use multiple expressions in a search
                request. For example: {"expression1":"_score*rating", "expression2":"(1/rank)*year"} For information
                about the variables, operators, and functions you can use in expressions, see Writing Expressions in the
                Amazon CloudSearch Developer Guide.
            facet: Specifies one or more fields for which to get facet information, and options that control how the
                facet information is returned. Each specified field must be facet-enabled in the domain configuration.
                The fields and options are specified in JSON using the form
                {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify
                the following faceting options: buckets specifies an array of the facet values or ranges to count.
                Ranges are specified using the same syntax that you use to search for a range of values. For more
                information, see Searching for a Range
            fq: Specifies a structured query that filters the results of a search without affecting how the results are
                scored and sorted. You use filterQuery in conjunction with the query parameter to filter the documents
                that match the constraints specified in the query parameter. Specifying a filter controls only which
                matching documents are included in the results, it has no effect on how they are scored and sorted. The
                filterQuery parameter supports the full structured query syntax. For more information about using
                filters, see Filtering Matching Documents in the Amazon CloudSearch Developer Guide.
            highlight: Retrieves highlights for matches in the specified text or text-array fields. Each specified field
                must be highlight enabled in the domain configuration. The fields and options are specified in JSON
                using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}.
                You can specify the following highlight options: format: specifies the format of the data in the text
                field: text or html. When data is returned as HTML, all non-alphanumeric characters are encoded. The
                default is html. max_phrases: specifies the maximum number of occurrences of the search term(s)
            partial: Enables partial results to be returned if one or more index partitions are unavailable. When your
                search index is partitioned across multiple search instances, by default Amazon CloudSearch only returns
                results if every partition can be queried. This means that the failure of a single search instance can
                result in 5xx (internal server) errors. When you enable partial results, Amazon CloudSearch returns
                whatever results are available and includes the percentage of documents searched in the search results
                (percent-searched). This enables you to more gracefully degrade your users' search experien
            q_options: Configures options for the query parser specified in the queryParser parameter. You specify the
                options in JSON using the following form {"OPTION1":"VALUE1","OPTION2":VALUE2"..."OPTIONN":"VALUEN"}.
                The options you can configure vary according to which parser you use: defaultOperator: The default
                operator used to combine individual terms in the search string. For example: defaultOperator: 'or'. For
                the dismax parser, you specify a percentage that represents the percentage of terms in the search string
                (rounded down) that must match, rather than a default operator. A value of 0% is the equivalen
            q_parser: Specifies which query parser to use to process the request. If queryParser is not specified,
                Amazon CloudSearch uses the simple query parser. Amazon CloudSearch supports four query parsers: simple:
                perform simple searches of text and text-array fields. By default, the simple query parser searches all
                text and text-array fields. You can specify which fields to search by with the queryOptions parameter.
                If you prefix a search term with a plus sign (+) documents must contain the term to be considered a
                match. (This is the default, unless you configure the default operator with the queryOptions pa
            return_: Specifies the field and expression values to include in the response. Multiple fields or
                expressions are specified as a comma-separated list. By default, a search response includes all return
                enabled fields (_all_fields). To return only the document IDs for the matching documents, specify
                _no_fields. To retrieve the relevance score calculated for each document, specify _score.
            size: Specifies the maximum number of search hits to include in the response.
            sort: Specifies the fields or custom expressions to use to sort the search results. Multiple fields or
                expressions are specified as a comma-separated list. You must specify the sort direction (asc or desc)
                for each field; for example, year desc,title asc. To use a field to sort results, the field must be
                sort-enabled in the domain configuration. Array type fields cannot be used for sorting. If no sort
                parameter is specified, results are sorted by their default relevance scores in descending order: _score
                desc. You can also sort by document ID (_id asc) and version (_version desc). For more informati
            start: Specifies the offset of the first search hit you want to return. Note that the result set is
                zero-based; the first result is at index 0. You can specify either the start or cursor parameter in a
                request, they are mutually exclusive. For more information, see Paginating Results in the Amazon
                CloudSearch Developer Guide.
            stats: Specifies one or more fields for which to get statistics information. Each specified field must be
                facet-enabled in the domain configuration. The fields are specified in JSON using the form:
                {"FIELD-A":{},"FIELD-B":{}} There are currently no options supported for statistics.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/2013-01-01/search?format=sdk&pretty=true"),
            query_params=[
                param[str]("q", q),
                param[str | None]("cursor", cursor),
                param[str | None]("expr", expr),
                param[str | None]("facet", facet),
                param[str | None]("fq", fq),
                param[str | None]("highlight", highlight),
                param[bool | None]("partial", partial),
                param[str | None]("q.options", q_options),
                param[QParserOrStr | None]("q.parser", q_parser),
                param[str | None]("return", return_),
                param[int | None]("size", size),
                param[str | None]("sort", sort),
                param[int | None]("start", start),
                param[str | None]("stats", stats),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchResponse],
            error_mapper=search_error_mapper,
            request_options=request_options,
        )

    async def suggest(
        self,
        q: str,
        suggester: str,
        *,
        size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SuggestResponse, SuggestErrorBody]:
        """Retrieves autocomplete suggestions for a partial query string. You can use suggestions enable you to display
        likely matches before users finish typing. In Amazon CloudSearch, suggestions are based on the contents of a
        particular text field. When you request suggestions, Amazon CloudSearch finds all of the documents whose values
        in the suggester field start with the specified query string. The beginning of the field must match the query
        string to be considered a match. For more information about configuring suggesters and retrieving suggestions,
        see Getting Suggestions in the Amazon CloudSearch Developer Guide. The endpoint for submitting Suggest requests
        is domain-specific. You submit suggest requests to a domain's search endpoint. To get the search endpoint for
        your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are
        also displayed on the domain dashboard in the Amazon CloudSearch console.

        Args:
            q: Specifies the string for which you want to get suggestions.
            suggester: Specifies the name of the suggester to use to find suggested matches.
            size: Specifies the maximum number of suggestions to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/2013-01-01/suggest?format=sdk&pretty=true"),
            query_params=[param[str]("q", q), param[str]("suggester", suggester), param[int | None]("size", size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SuggestResponse],
            error_mapper=suggest_error_mapper,
            request_options=request_options,
        )

    async def update_availability_options(
        self,
        body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAvailabilityOptionsErrorBody]:
        """Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch
        domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a
        service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more
        information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAvailabilityOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_availability_options_error_mapper,
            request_options=request_options,
        )

    async def update_domain_endpoint_options(
        self,
        body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDomainEndpointOptionsErrorBody]:
        """Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over
        HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateDomainEndpointOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_domain_endpoint_options_error_mapper,
            request_options=request_options,
        )

    async def update_scaling_parameters(
        self,
        body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateScalingParametersErrorBody]:
        """Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance
        type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of
        data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is
        enabled, these values control the resources used per Availability Zone. For more information, see Configuring
        Scaling Options in the Amazon CloudSearch Developer Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateScalingParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_scaling_parameters_error_mapper,
            request_options=request_options,
        )

    async def update_service_access_policies(
        self,
        body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateServiceAccessPoliciesErrorBody]:
        """Configures the access rules that control access to the domain's document and search endpoints. For more
        information, see Configuring Access for an Amazon CloudSearch Domain.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateServiceAccessPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_service_access_policies_error_mapper,
            request_options=request_options,
        )

    async def upload_documents(
        self,
        content_type: ContentTypeOrStr,
        *,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UploadDocumentsResponse, UploadDocumentsErrorBody]:
        """Posts a batch of documents to a search domain for indexing. A document batch is a collection of add and
        delete operations that represent the documents you want to add, update, or delete from your domain. Batches can
        be described in either JSON or XML. Each item that you want Amazon CloudSearch to return as a search result
        (such as a product) is represented as a document. Every document has a unique ID and one or more fields that
        contain the data that you want to search and return in results. Individual documents cannot contain more than 1
        MB of data. The entire batch cannot exceed 5 MB. To get the best possible upload performance, group add and
        delete operations in batches that are close the 5 MB limit. Submitting a large volume of single-document batches
        can overload a domain's document service. The endpoint for submitting UploadDocuments requests is
        domain-specific. To get the document endpoint for your domain, use the Amazon CloudSearch configuration service
        DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon
        CloudSearch console. For more information about formatting your data for Amazon CloudSearch, see Preparing Your
        Data in th

        Args:
            content_type: The format of the batch you are uploading. Amazon CloudSearch supports two document batch
                formats: application/json application/xml
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/2013-01-01/documents/batch?format=sdk"),
            headers=[param[ContentTypeOrStr]("Content-Type", content_type), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UploadDocumentsResponse],
            error_mapper=upload_documents_error_mapper,
            request_options=request_options,
        )
