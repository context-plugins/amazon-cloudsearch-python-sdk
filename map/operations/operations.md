<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cloudsearch/apis/operations.py` · 24 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.build_suggesters

- **Route**: `POST /?Action=BuildSuggesters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def build_suggesters(body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BuildSuggestersErrorBody]`
- **Error**: `BuildSuggestersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionBuildSuggestersRequest` | `amazon_cloudsearch/models/action_build_suggesters_request.py` |
| `ActionBuildSuggestersRequestDict` | `amazon_cloudsearch/models/action_build_suggesters_request.py` |
| `BuildSuggestersErrorBody` | `amazon_cloudsearch/errors/build_suggesters_error.py` |

### client.operations.define_analysis_scheme

- **Route**: `POST /?Action=DefineAnalysisScheme`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def define_analysis_scheme(body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DefineAnalysisSchemeErrorBody]`
- **Error**: `DefineAnalysisSchemeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDefineAnalysisSchemeRequest` | `amazon_cloudsearch/models/action_define_analysis_scheme_request.py` |
| `ActionDefineAnalysisSchemeRequestDict` | `amazon_cloudsearch/models/action_define_analysis_scheme_request.py` |
| `DefineAnalysisSchemeErrorBody` | `amazon_cloudsearch/errors/define_analysis_scheme_error.py` |

### client.operations.define_expression

- **Route**: `POST /?Action=DefineExpression`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def define_expression(body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DefineExpressionErrorBody]`
- **Error**: `DefineExpressionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDefineExpressionRequest` | `amazon_cloudsearch/models/action_define_expression_request.py` |
| `ActionDefineExpressionRequestDict` | `amazon_cloudsearch/models/action_define_expression_request.py` |
| `DefineExpressionErrorBody` | `amazon_cloudsearch/errors/define_expression_error.py` |

### client.operations.define_index_field2

- **Route**: `POST /?Action=DefineIndexField`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def define_index_field2(body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DefineIndexField2ErrorBody]`
- **Error**: `DefineIndexField2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDefineIndexFieldRequest` | `amazon_cloudsearch/models/action_define_index_field_request.py` |
| `ActionDefineIndexFieldRequestDict` | `amazon_cloudsearch/models/action_define_index_field_request.py` |
| `DefineIndexField2ErrorBody` | `amazon_cloudsearch/errors/define_index_field2_error.py` |

### client.operations.define_suggester

- **Route**: `POST /?Action=DefineSuggester`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def define_suggester(body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DefineSuggesterErrorBody]`
- **Error**: `DefineSuggesterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDefineSuggesterRequest` | `amazon_cloudsearch/models/action_define_suggester_request.py` |
| `ActionDefineSuggesterRequestDict` | `amazon_cloudsearch/models/action_define_suggester_request.py` |
| `DefineSuggesterErrorBody` | `amazon_cloudsearch/errors/define_suggester_error.py` |

### client.operations.delete_analysis_scheme

- **Route**: `POST /?Action=DeleteAnalysisScheme`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_analysis_scheme(body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAnalysisSchemeErrorBody]`
- **Error**: `DeleteAnalysisSchemeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteAnalysisSchemeRequest` | `amazon_cloudsearch/models/action_delete_analysis_scheme_request.py` |
| `ActionDeleteAnalysisSchemeRequestDict` | `amazon_cloudsearch/models/action_delete_analysis_scheme_request.py` |
| `DeleteAnalysisSchemeErrorBody` | `amazon_cloudsearch/errors/delete_analysis_scheme_error.py` |

### client.operations.delete_expression

- **Route**: `POST /?Action=DeleteExpression`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_expression(body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteExpressionErrorBody]`
- **Error**: `DeleteExpressionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteExpressionRequest` | `amazon_cloudsearch/models/action_delete_expression_request.py` |
| `ActionDeleteExpressionRequestDict` | `amazon_cloudsearch/models/action_delete_expression_request.py` |
| `DeleteExpressionErrorBody` | `amazon_cloudsearch/errors/delete_expression_error.py` |

### client.operations.delete_suggester

- **Route**: `POST /?Action=DeleteSuggester`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_suggester(body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSuggesterErrorBody]`
- **Error**: `DeleteSuggesterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSuggesterRequest` | `amazon_cloudsearch/models/action_delete_suggester_request.py` |
| `ActionDeleteSuggesterRequestDict` | `amazon_cloudsearch/models/action_delete_suggester_request.py` |
| `DeleteSuggesterErrorBody` | `amazon_cloudsearch/errors/delete_suggester_error.py` |

### client.operations.describe_analysis_schemes

- **Route**: `POST /?Action=DescribeAnalysisSchemes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_analysis_schemes(body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAnalysisSchemesErrorBody]`
- **Error**: `DescribeAnalysisSchemesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAnalysisSchemesRequest` | `amazon_cloudsearch/models/action_describe_analysis_schemes_request.py` |
| `ActionDescribeAnalysisSchemesRequestDict` | `amazon_cloudsearch/models/action_describe_analysis_schemes_request.py` |
| `DescribeAnalysisSchemesErrorBody` | `amazon_cloudsearch/errors/describe_analysis_schemes_error.py` |

### client.operations.describe_availability_options

- **Route**: `POST /?Action=DescribeAvailabilityOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_availability_options(body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAvailabilityOptionsErrorBody]`
- **Error**: `DescribeAvailabilityOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeAvailabilityOptionsRequest` | `amazon_cloudsearch/models/action_describe_availability_options_request.py` |
| `ActionDescribeAvailabilityOptionsRequestDict` | `amazon_cloudsearch/models/action_describe_availability_options_request.py` |
| `DescribeAvailabilityOptionsErrorBody` | `amazon_cloudsearch/errors/describe_availability_options_error.py` |

### client.operations.describe_domain_endpoint_options

- **Route**: `POST /?Action=DescribeDomainEndpointOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_domain_endpoint_options(body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDomainEndpointOptionsErrorBody]`
- **Error**: `DescribeDomainEndpointOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDomainEndpointOptionsRequest` | `amazon_cloudsearch/models/action_describe_domain_endpoint_options_request.py` |
| `ActionDescribeDomainEndpointOptionsRequestDict` | `amazon_cloudsearch/models/action_describe_domain_endpoint_options_request.py` |
| `DescribeDomainEndpointOptionsErrorBody` | `amazon_cloudsearch/errors/describe_domain_endpoint_options_error.py` |

### client.operations.describe_expressions

- **Route**: `POST /?Action=DescribeExpressions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_expressions(body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExpressionsErrorBody]`
- **Error**: `DescribeExpressionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeExpressionsRequest` | `amazon_cloudsearch/models/action_describe_expressions_request.py` |
| `ActionDescribeExpressionsRequestDict` | `amazon_cloudsearch/models/action_describe_expressions_request.py` |
| `DescribeExpressionsErrorBody` | `amazon_cloudsearch/errors/describe_expressions_error.py` |

### client.operations.describe_scaling_parameters

- **Route**: `POST /?Action=DescribeScalingParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scaling_parameters(body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeScalingParametersErrorBody]`
- **Error**: `DescribeScalingParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeScalingParametersRequest` | `amazon_cloudsearch/models/action_describe_scaling_parameters_request.py` |
| `ActionDescribeScalingParametersRequestDict` | `amazon_cloudsearch/models/action_describe_scaling_parameters_request.py` |
| `DescribeScalingParametersErrorBody` | `amazon_cloudsearch/errors/describe_scaling_parameters_error.py` |

### client.operations.describe_service_access_policies

- **Route**: `POST /?Action=DescribeServiceAccessPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_service_access_policies(body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServiceAccessPoliciesErrorBody]`
- **Error**: `DescribeServiceAccessPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeServiceAccessPoliciesRequest` | `amazon_cloudsearch/models/action_describe_service_access_policies_request.py` |
| `ActionDescribeServiceAccessPoliciesRequestDict` | `amazon_cloudsearch/models/action_describe_service_access_policies_request.py` |
| `DescribeServiceAccessPoliciesErrorBody` | `amazon_cloudsearch/errors/describe_service_access_policies_error.py` |

### client.operations.describe_suggesters

- **Route**: `POST /?Action=DescribeSuggesters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_suggesters(body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSuggestersErrorBody]`
- **Error**: `DescribeSuggestersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeSuggestersRequest` | `amazon_cloudsearch/models/action_describe_suggesters_request.py` |
| `ActionDescribeSuggestersRequestDict` | `amazon_cloudsearch/models/action_describe_suggesters_request.py` |
| `DescribeSuggestersErrorBody` | `amazon_cloudsearch/errors/describe_suggesters_error.py` |

### client.operations.index_documents2

- **Route**: `POST /?Action=IndexDocuments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def index_documents2(body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IndexDocuments2ErrorBody]`
- **Error**: `IndexDocuments2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionIndexDocumentsRequest` | `amazon_cloudsearch/models/action_index_documents_request.py` |
| `ActionIndexDocumentsRequestDict` | `amazon_cloudsearch/models/action_index_documents_request.py` |
| `IndexDocuments2ErrorBody` | `amazon_cloudsearch/errors/index_documents2_error.py` |

### client.operations.list_domain_names

- **Route**: `POST /?Action=ListDomainNames`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_domain_names(body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDomainNamesErrorBody]`
- **Error**: `ListDomainNamesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListDomainNamesRequest` | `amazon_cloudsearch/models/action_list_domain_names_request.py` |
| `ActionListDomainNamesRequestDict` | `amazon_cloudsearch/models/action_list_domain_names_request.py` |
| `ListDomainNamesErrorBody` | `amazon_cloudsearch/errors/list_domain_names_error.py` |

### client.operations.search

- **Route**: `GET /2013-01-01/search?format=sdk&pretty=true`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def search(q: str, *, cursor: str | None = None, expr: str | None = None, facet: str | None = None, fq: str | None = None, highlight: str | None = None, partial: bool | None = None, q_options: str | None = None, q_parser: QParserOrStr | None = None, return_: str | None = None, size: int | None = None, sort: str | None = None, start: int | None = None, stats: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `cursor` — query · `expr` — query · `facet` — query · `fq` — query · `highlight` — query · `partial` — query · `q_options` — query `q.options` · `q_parser` — query `q.parser` · `return_` — query `return` · `size` — query · `sort` — query · `start` — query · `stats` — query
- **Returns (parsed)**: `SearchResponse`
- **Returns (raw)**: `ApiResult[SearchResponse, SearchErrorBody]`
- **Error**: `SearchErrorBody` — **Case A (typed)**
- **Error arms**: `SearchException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QParserOrStr` | `amazon_cloudsearch/models/enums/q_parser.py` |
| `SearchResponse` | `amazon_cloudsearch/models/search_response.py` |
| `SearchErrorBody` | `amazon_cloudsearch/errors/search_error.py` |
| `SearchException` | `amazon_cloudsearch/models/search_exception.py` |

### client.operations.suggest

- **Route**: `GET /2013-01-01/suggest?format=sdk&pretty=true`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def suggest(q: str, suggester: str, *, size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`, `suggester`
- **Params**: `q` — query · `suggester` — query · `size` — query
- **Returns (parsed)**: `SuggestResponse`
- **Returns (raw)**: `ApiResult[SuggestResponse, SuggestErrorBody]`
- **Error**: `SuggestErrorBody` — **Case A (typed)**
- **Error arms**: `SearchException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuggestResponse` | `amazon_cloudsearch/models/suggest_response.py` |
| `SuggestErrorBody` | `amazon_cloudsearch/errors/suggest_error.py` |
| `SearchException` | `amazon_cloudsearch/models/search_exception.py` |

### client.operations.update_availability_options

- **Route**: `POST /?Action=UpdateAvailabilityOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_availability_options(body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAvailabilityOptionsErrorBody]`
- **Error**: `UpdateAvailabilityOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateAvailabilityOptionsRequest` | `amazon_cloudsearch/models/action_update_availability_options_request.py` |
| `ActionUpdateAvailabilityOptionsRequestDict` | `amazon_cloudsearch/models/action_update_availability_options_request.py` |
| `UpdateAvailabilityOptionsErrorBody` | `amazon_cloudsearch/errors/update_availability_options_error.py` |

### client.operations.update_domain_endpoint_options

- **Route**: `POST /?Action=UpdateDomainEndpointOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_domain_endpoint_options(body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDomainEndpointOptionsErrorBody]`
- **Error**: `UpdateDomainEndpointOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateDomainEndpointOptionsRequest` | `amazon_cloudsearch/models/action_update_domain_endpoint_options_request.py` |
| `ActionUpdateDomainEndpointOptionsRequestDict` | `amazon_cloudsearch/models/action_update_domain_endpoint_options_request.py` |
| `UpdateDomainEndpointOptionsErrorBody` | `amazon_cloudsearch/errors/update_domain_endpoint_options_error.py` |

### client.operations.update_scaling_parameters

- **Route**: `POST /?Action=UpdateScalingParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_scaling_parameters(body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateScalingParametersErrorBody]`
- **Error**: `UpdateScalingParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateScalingParametersRequest` | `amazon_cloudsearch/models/action_update_scaling_parameters_request.py` |
| `ActionUpdateScalingParametersRequestDict` | `amazon_cloudsearch/models/action_update_scaling_parameters_request.py` |
| `UpdateScalingParametersErrorBody` | `amazon_cloudsearch/errors/update_scaling_parameters_error.py` |

### client.operations.update_service_access_policies

- **Route**: `POST /?Action=UpdateServiceAccessPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_service_access_policies(body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceAccessPoliciesErrorBody]`
- **Error**: `UpdateServiceAccessPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateServiceAccessPoliciesRequest` | `amazon_cloudsearch/models/action_update_service_access_policies_request.py` |
| `ActionUpdateServiceAccessPoliciesRequestDict` | `amazon_cloudsearch/models/action_update_service_access_policies_request.py` |
| `UpdateServiceAccessPoliciesErrorBody` | `amazon_cloudsearch/errors/update_service_access_policies_error.py` |

### client.operations.upload_documents

- **Route**: `POST /2013-01-01/documents/batch?format=sdk`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def upload_documents(content_type: ContentTypeOrStr, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`
- **Params**: `content_type` — header `Content-Type` · `body` — JSON body
- **Returns (parsed)**: `UploadDocumentsResponse`
- **Returns (raw)**: `ApiResult[UploadDocumentsResponse, UploadDocumentsErrorBody]`
- **Error**: `UploadDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `DocumentServiceException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `amazon_cloudsearch/models/enums/content_type.py` |
| `UploadDocumentsResponse` | `amazon_cloudsearch/models/upload_documents_response.py` |
| `UploadDocumentsErrorBody` | `amazon_cloudsearch/errors/upload_documents_error.py` |
| `DocumentServiceException` | `amazon_cloudsearch/models/document_service_exception.py` |

