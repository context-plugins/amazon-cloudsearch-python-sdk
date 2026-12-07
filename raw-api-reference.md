# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCloudsearchClient](amazon_cloudsearch/client.py)

## Domains

> Source: [Domains](amazon_cloudsearch/apis/domains.py)

<details>
<summary><code>def create_domain(body: ActionCreateDomainRequest | ActionCreateDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new search domain. For more information, see Creating a Search Domain in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain(ActionCreateDomainRequest(domain_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain(
    ActionCreateDomainRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDomainRequest](amazon_cloudsearch/models/action_create_domain_request.py) \| [ActionCreateDomainRequestDict](amazon_cloudsearch/models/action_create_domain_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [CreateDomainErrorBody](amazon_cloudsearch/errors/create_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](amazon_cloudsearch/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes a search domain and all of its data. Once a domain has been deleted, it cannot be recovered. For more information, see Deleting a Search Domain in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain(ActionDeleteDomainRequest(domain_name="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain(
    ActionDeleteDomainRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDomainRequest](amazon_cloudsearch/models/action_delete_domain_request.py) \| [ActionDeleteDomainRequestDict](amazon_cloudsearch/models/action_delete_domain_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DeleteDomainErrorBody](amazon_cloudsearch/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](amazon_cloudsearch/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domains(body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the search domains owned by this account. Can be limited to specific domains. Shows all domains by default. To get the number of searchable documents in a domain, use the console or submit a matchall request to your domain's search endpoint: q=matchall&amp;q.parser=structured&amp;size=0. For more information, see Getting Information about a Search Domain in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.describe_domains(ActionDescribeDomainsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.describe_domains(ActionDescribeDomainsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDomainsRequest](amazon_cloudsearch/models/action_describe_domains_request.py) \| [ActionDescribeDomainsRequestDict](amazon_cloudsearch/models/action_describe_domains_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeDomainsErrorBody](amazon_cloudsearch/errors/describe_domains_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDomainsErrorBody](amazon_cloudsearch/errors/describe_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def index_documents(body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IndexDocumentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tells the search domain to start indexing its documents using the latest indexing options. This operation must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.index_documents(
    ActionIndexDocumentsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndexDocumentsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.index_documents(
    ActionIndexDocumentsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndexDocumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionIndexDocumentsRequest](amazon_cloudsearch/models/action_index_documents_request.py) \| [ActionIndexDocumentsRequestDict](amazon_cloudsearch/models/action_index_documents_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [IndexDocumentsErrorBody](amazon_cloudsearch/errors/index_documents_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IndexDocumentsErrorBody](amazon_cloudsearch/errors/index_documents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IndexFields

> Source: [IndexFields](amazon_cloudsearch/apis/index_fields.py)

<details>
<summary><code>def define_index_field(body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DefineIndexFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must specify the name of the domain you are configuring and an index field configuration. The index field configuration specifies a unique name, the index field type, and the options you want to configure for the field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_fields.with_raw_response.define_index_field(
    ActionDefineIndexFieldRequest(
        domain_name="some example string",
        index_field=IndexField(index_field_name="some example string", index_field_type=IndexFieldType.INT),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineIndexFieldErrorBody
```

**Async**

```python
result = await async_client.index_fields.with_raw_response.define_index_field(
    ActionDefineIndexFieldRequest(
        domain_name="some example string",
        index_field=IndexField(index_field_name="some example string", index_field_type=IndexFieldType.INT),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineIndexFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDefineIndexFieldRequest](amazon_cloudsearch/models/action_define_index_field_request.py) \| [ActionDefineIndexFieldRequestDict](amazon_cloudsearch/models/action_define_index_field_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DefineIndexFieldErrorBody](amazon_cloudsearch/errors/define_index_field_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DefineIndexFieldErrorBody](amazon_cloudsearch/errors/define_index_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_index_field(body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIndexFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an IndexField from the search domain. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_fields.with_raw_response.delete_index_field(
    ActionDeleteIndexFieldRequest(domain_name="some example string", index_field_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexFieldErrorBody
```

**Async**

```python
result = await async_client.index_fields.with_raw_response.delete_index_field(
    ActionDeleteIndexFieldRequest(domain_name="some example string", index_field_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteIndexFieldRequest](amazon_cloudsearch/models/action_delete_index_field_request.py) \| [ActionDeleteIndexFieldRequestDict](amazon_cloudsearch/models/action_delete_index_field_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DeleteIndexFieldErrorBody](amazon_cloudsearch/errors/delete_index_field_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIndexFieldErrorBody](amazon_cloudsearch/errors/delete_index_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_index_fields(body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIndexFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the index fields configured for the search domain. Can be limited to specific fields by name. By default, shows all fields and includes any pending changes to the configuration. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Getting Domain Information in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.index_fields.with_raw_response.describe_index_fields(
    ActionDescribeIndexFieldsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexFieldsErrorBody
```

**Async**

```python
result = await async_client.index_fields.with_raw_response.describe_index_fields(
    ActionDescribeIndexFieldsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeIndexFieldsRequest](amazon_cloudsearch/models/action_describe_index_fields_request.py) \| [ActionDescribeIndexFieldsRequestDict](amazon_cloudsearch/models/action_describe_index_fields_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeIndexFieldsErrorBody](amazon_cloudsearch/errors/describe_index_fields_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIndexFieldsErrorBody](amazon_cloudsearch/errors/describe_index_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloudsearch/apis/operations.py)

<details>
<summary><code>def build_suggesters(body: ActionBuildSuggestersRequest | ActionBuildSuggestersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BuildSuggestersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Indexes the search suggestions. For more information, see Configuring Suggesters in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.build_suggesters(
    ActionBuildSuggestersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BuildSuggestersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.build_suggesters(
    ActionBuildSuggestersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BuildSuggestersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionBuildSuggestersRequest](amazon_cloudsearch/models/action_build_suggesters_request.py) \| [ActionBuildSuggestersRequestDict](amazon_cloudsearch/models/action_build_suggesters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [BuildSuggestersErrorBody](amazon_cloudsearch/errors/build_suggesters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BuildSuggestersErrorBody](amazon_cloudsearch/errors/build_suggesters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def define_analysis_scheme(body: ActionDefineAnalysisSchemeRequest | ActionDefineAnalysisSchemeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DefineAnalysisSchemeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures an analysis scheme that can be applied to a text or text-array field to define language-specific text processing options. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.define_analysis_scheme(
    ActionDefineAnalysisSchemeRequest(
        domain_name="some example string",
        analysis_scheme=AnalysisScheme(
            analysis_scheme_name="some example string", analysis_scheme_language=AnalysisSchemeLanguage.AR
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineAnalysisSchemeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.define_analysis_scheme(
    ActionDefineAnalysisSchemeRequest(
        domain_name="some example string",
        analysis_scheme=AnalysisScheme(
            analysis_scheme_name="some example string", analysis_scheme_language=AnalysisSchemeLanguage.AR
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineAnalysisSchemeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDefineAnalysisSchemeRequest](amazon_cloudsearch/models/action_define_analysis_scheme_request.py) \| [ActionDefineAnalysisSchemeRequestDict](amazon_cloudsearch/models/action_define_analysis_scheme_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DefineAnalysisSchemeErrorBody](amazon_cloudsearch/errors/define_analysis_scheme_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DefineAnalysisSchemeErrorBody](amazon_cloudsearch/errors/define_analysis_scheme_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def define_expression(body: ActionDefineExpressionRequest | ActionDefineExpressionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DefineExpressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures an Expression for the search domain. Used to create new expressions and modify existing ones. If the expression exists, the new configuration replaces the old one. For more information, see Configuring Expressions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.define_expression(
    ActionDefineExpressionRequest(
        domain_name="some example string",
        expression=Expression(expression_name="some example string", expression_value="some example string"),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineExpressionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.define_expression(
    ActionDefineExpressionRequest(
        domain_name="some example string",
        expression=Expression(expression_name="some example string", expression_value="some example string"),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineExpressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDefineExpressionRequest](amazon_cloudsearch/models/action_define_expression_request.py) \| [ActionDefineExpressionRequestDict](amazon_cloudsearch/models/action_define_expression_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DefineExpressionErrorBody](amazon_cloudsearch/errors/define_expression_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DefineExpressionErrorBody](amazon_cloudsearch/errors/define_expression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def define_index_field2(body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DefineIndexField2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures an IndexField for the search domain. Used to create new fields and modify existing ones. You must specify the name of the domain you are configuring and an index field configuration. The index field configuration specifies a unique name, the index field type, and the options you want to configure for the field. The options you can specify depend on the IndexFieldType. If the field exists, the new configuration replaces the old one. For more information, see Configuring Index Fields in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.define_index_field2(
    ActionDefineIndexFieldRequest(
        domain_name="some example string",
        index_field=IndexField(index_field_name="some example string", index_field_type=IndexFieldType.INT),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineIndexField2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.define_index_field2(
    ActionDefineIndexFieldRequest(
        domain_name="some example string",
        index_field=IndexField(index_field_name="some example string", index_field_type=IndexFieldType.INT),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineIndexField2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDefineIndexFieldRequest](amazon_cloudsearch/models/action_define_index_field_request.py) \| [ActionDefineIndexFieldRequestDict](amazon_cloudsearch/models/action_define_index_field_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DefineIndexField2ErrorBody](amazon_cloudsearch/errors/define_index_field2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DefineIndexField2ErrorBody](amazon_cloudsearch/errors/define_index_field2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def define_suggester(body: ActionDefineSuggesterRequest | ActionDefineSuggesterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DefineSuggesterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures a suggester for a domain. A suggester enables you to display possible matches before users finish typing their queries. When you configure a suggester, you must specify the name of the text field you want to search for possible matches and a unique name for the suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.define_suggester(
    ActionDefineSuggesterRequest(
        domain_name="some example string",
        suggester=Suggester(
            suggester_name="some example string",
            document_suggester_options=DocumentSuggesterOptions(source_field="some example string"),
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineSuggesterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.define_suggester(
    ActionDefineSuggesterRequest(
        domain_name="some example string",
        suggester=Suggester(
            suggester_name="some example string",
            document_suggester_options=DocumentSuggesterOptions(source_field="some example string"),
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DefineSuggesterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDefineSuggesterRequest](amazon_cloudsearch/models/action_define_suggester_request.py) \| [ActionDefineSuggesterRequestDict](amazon_cloudsearch/models/action_define_suggester_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DefineSuggesterErrorBody](amazon_cloudsearch/errors/define_suggester_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DefineSuggesterErrorBody](amazon_cloudsearch/errors/define_suggester_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_analysis_scheme(body: ActionDeleteAnalysisSchemeRequest | ActionDeleteAnalysisSchemeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAnalysisSchemeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an analysis scheme. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_analysis_scheme(
    ActionDeleteAnalysisSchemeRequest(domain_name="some example string", analysis_scheme_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalysisSchemeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_analysis_scheme(
    ActionDeleteAnalysisSchemeRequest(domain_name="some example string", analysis_scheme_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnalysisSchemeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteAnalysisSchemeRequest](amazon_cloudsearch/models/action_delete_analysis_scheme_request.py) \| [ActionDeleteAnalysisSchemeRequestDict](amazon_cloudsearch/models/action_delete_analysis_scheme_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DeleteAnalysisSchemeErrorBody](amazon_cloudsearch/errors/delete_analysis_scheme_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAnalysisSchemeErrorBody](amazon_cloudsearch/errors/delete_analysis_scheme_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_expression(body: ActionDeleteExpressionRequest | ActionDeleteExpressionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteExpressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an Expression from the search domain. For more information, see Configuring Expressions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_expression(
    ActionDeleteExpressionRequest(domain_name="some example string", expression_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExpressionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_expression(
    ActionDeleteExpressionRequest(domain_name="some example string", expression_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExpressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteExpressionRequest](amazon_cloudsearch/models/action_delete_expression_request.py) \| [ActionDeleteExpressionRequestDict](amazon_cloudsearch/models/action_delete_expression_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DeleteExpressionErrorBody](amazon_cloudsearch/errors/delete_expression_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteExpressionErrorBody](amazon_cloudsearch/errors/delete_expression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_suggester(body: ActionDeleteSuggesterRequest | ActionDeleteSuggesterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSuggesterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a suggester. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_suggester(
    ActionDeleteSuggesterRequest(domain_name="some example string", suggester_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSuggesterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_suggester(
    ActionDeleteSuggesterRequest(domain_name="some example string", suggester_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSuggesterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSuggesterRequest](amazon_cloudsearch/models/action_delete_suggester_request.py) \| [ActionDeleteSuggesterRequestDict](amazon_cloudsearch/models/action_delete_suggester_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DeleteSuggesterErrorBody](amazon_cloudsearch/errors/delete_suggester_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSuggesterErrorBody](amazon_cloudsearch/errors/delete_suggester_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_analysis_schemes(body: ActionDescribeAnalysisSchemesRequest | ActionDescribeAnalysisSchemesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAnalysisSchemesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the analysis schemes configured for a domain. An analysis scheme defines language-specific text processing options for a text field. Can be limited to specific analysis schemes by name. By default, shows all analysis schemes and includes any pending changes to the configuration. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Configuring Analysis Schemes in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_analysis_schemes(
    ActionDescribeAnalysisSchemesRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAnalysisSchemesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_analysis_schemes(
    ActionDescribeAnalysisSchemesRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAnalysisSchemesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAnalysisSchemesRequest](amazon_cloudsearch/models/action_describe_analysis_schemes_request.py) \| [ActionDescribeAnalysisSchemesRequestDict](amazon_cloudsearch/models/action_describe_analysis_schemes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeAnalysisSchemesErrorBody](amazon_cloudsearch/errors/describe_analysis_schemes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAnalysisSchemesErrorBody](amazon_cloudsearch/errors/describe_analysis_schemes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_availability_options(body: ActionDescribeAvailabilityOptionsRequest | ActionDescribeAvailabilityOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAvailabilityOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the availability options configured for a domain. By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_availability_options(
    ActionDescribeAvailabilityOptionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAvailabilityOptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_availability_options(
    ActionDescribeAvailabilityOptionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAvailabilityOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAvailabilityOptionsRequest](amazon_cloudsearch/models/action_describe_availability_options_request.py) \| [ActionDescribeAvailabilityOptionsRequestDict](amazon_cloudsearch/models/action_describe_availability_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeAvailabilityOptionsErrorBody](amazon_cloudsearch/errors/describe_availability_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAvailabilityOptionsErrorBody](amazon_cloudsearch/errors/describe_availability_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_endpoint_options(body: ActionDescribeDomainEndpointOptionsRequest | ActionDescribeDomainEndpointOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDomainEndpointOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the domain's endpoint options, specifically whether all requests to the domain must arrive over HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_domain_endpoint_options(
    ActionDescribeDomainEndpointOptionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainEndpointOptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_domain_endpoint_options(
    ActionDescribeDomainEndpointOptionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainEndpointOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDomainEndpointOptionsRequest](amazon_cloudsearch/models/action_describe_domain_endpoint_options_request.py) \| [ActionDescribeDomainEndpointOptionsRequestDict](amazon_cloudsearch/models/action_describe_domain_endpoint_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeDomainEndpointOptionsErrorBody](amazon_cloudsearch/errors/describe_domain_endpoint_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDomainEndpointOptionsErrorBody](amazon_cloudsearch/errors/describe_domain_endpoint_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_expressions(body: ActionDescribeExpressionsRequest | ActionDescribeExpressionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExpressionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the expressions configured for the search domain. Can be limited to specific expressions by name. By default, shows all expressions and includes any pending changes to the configuration. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Configuring Expressions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_expressions(
    ActionDescribeExpressionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExpressionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_expressions(
    ActionDescribeExpressionsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExpressionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeExpressionsRequest](amazon_cloudsearch/models/action_describe_expressions_request.py) \| [ActionDescribeExpressionsRequestDict](amazon_cloudsearch/models/action_describe_expressions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeExpressionsErrorBody](amazon_cloudsearch/errors/describe_expressions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExpressionsErrorBody](amazon_cloudsearch/errors/describe_expressions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scaling_parameters(body: ActionDescribeScalingParametersRequest | ActionDescribeScalingParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeScalingParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the scaling parameters configured for a domain. A domain's scaling parameters specify the desired search instance type and replication count. For more information, see Configuring Scaling Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_scaling_parameters(
    ActionDescribeScalingParametersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_scaling_parameters(
    ActionDescribeScalingParametersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScalingParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeScalingParametersRequest](amazon_cloudsearch/models/action_describe_scaling_parameters_request.py) \| [ActionDescribeScalingParametersRequestDict](amazon_cloudsearch/models/action_describe_scaling_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeScalingParametersErrorBody](amazon_cloudsearch/errors/describe_scaling_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeScalingParametersErrorBody](amazon_cloudsearch/errors/describe_scaling_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_service_access_policies(body: ActionDescribeServiceAccessPoliciesRequest | ActionDescribeServiceAccessPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServiceAccessPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the access policies that control access to the domain's document and search endpoints. By default, shows the configuration with any pending changes. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Configuring Access for a Search Domain in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_service_access_policies(
    ActionDescribeServiceAccessPoliciesRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceAccessPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_service_access_policies(
    ActionDescribeServiceAccessPoliciesRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServiceAccessPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeServiceAccessPoliciesRequest](amazon_cloudsearch/models/action_describe_service_access_policies_request.py) \| [ActionDescribeServiceAccessPoliciesRequestDict](amazon_cloudsearch/models/action_describe_service_access_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeServiceAccessPoliciesErrorBody](amazon_cloudsearch/errors/describe_service_access_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServiceAccessPoliciesErrorBody](amazon_cloudsearch/errors/describe_service_access_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_suggesters(body: ActionDescribeSuggestersRequest | ActionDescribeSuggestersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSuggestersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the suggesters configured for a domain. A suggester enables you to display possible matches before users finish typing their queries. Can be limited to specific suggesters by name. By default, shows all suggesters and includes any pending changes to the configuration. Set the Deployed option to true to show the active configuration and exclude pending changes. For more information, see Getting Search Suggestions in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_suggesters(
    ActionDescribeSuggestersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSuggestersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_suggesters(
    ActionDescribeSuggestersRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSuggestersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeSuggestersRequest](amazon_cloudsearch/models/action_describe_suggesters_request.py) \| [ActionDescribeSuggestersRequestDict](amazon_cloudsearch/models/action_describe_suggesters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [DescribeSuggestersErrorBody](amazon_cloudsearch/errors/describe_suggesters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSuggestersErrorBody](amazon_cloudsearch/errors/describe_suggesters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def index_documents2(body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IndexDocuments2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tells the search domain to start indexing its documents using the latest indexing options. This operation must be invoked to activate options whose OptionStatus is RequiresIndexDocuments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.index_documents2(
    ActionIndexDocumentsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndexDocuments2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.index_documents2(
    ActionIndexDocumentsRequest(domain_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndexDocuments2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionIndexDocumentsRequest](amazon_cloudsearch/models/action_index_documents_request.py) \| [ActionIndexDocumentsRequestDict](amazon_cloudsearch/models/action_index_documents_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [IndexDocuments2ErrorBody](amazon_cloudsearch/errors/index_documents2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IndexDocuments2ErrorBody](amazon_cloudsearch/errors/index_documents2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_names(body: ActionListDomainNamesRequest | ActionListDomainNamesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDomainNamesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all search domains owned by an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_domain_names(ActionListDomainNamesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNamesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_domain_names(ActionListDomainNamesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainNamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListDomainNamesRequest](amazon_cloudsearch/models/action_list_domain_names_request.py) \| [ActionListDomainNamesRequestDict](amazon_cloudsearch/models/action_list_domain_names_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [ListDomainNamesErrorBody](amazon_cloudsearch/errors/list_domain_names_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDomainNamesErrorBody](amazon_cloudsearch/errors/list_domain_names_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search(q: str, *, cursor: str | None = None, expr: str | None = None, facet: str | None = None, fq: str | None = None, highlight: str | None = None, partial: bool | None = None, q_options: str | None = None, q_parser: QParserOrStr | None = None, return_: str | None = None, size: int | None = None, sort: str | None = None, start: int | None = None, stats: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchResponse, SearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of documents that match the specified search criteria. How you specify the search criteria depends on which query parser you use. Amazon CloudSearch supports four query parsers: simple: search all text and text-array fields for the specified string. Search for phrases, individual terms, and prefixes. structured: search specific fields, construct compound queries using Boolean operators, and use advanced features such as term boosting and proximity searching. lucene: specify search criteria using the Apache Lucene query parser syntax. dismax: specify search criteria using the simplified subset of the Apache Lucene query parser syntax defined by the DisMax query parser. For more information, see Searching Your Data in the Amazon CloudSearch Developer Guide. The endpoint for submitting Search requests is domain-specific. You submit search requests to a domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon CloudSearch console.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Specifies the search criteria for the request. How you specify the search criteria depends on the query parser used for the request and the parser options specified in the queryOptions parameter. By default, the simple query parser is used to process requests. To use the structured, lucene, or dismax query parser, you must also specify the queryParser parameter. For more information about specifying search criteria, see Searching Your Data in the Amazon CloudSearch Developer Guide. |
| <code>cursor</code> | <code>str \| None</code> | Retrieves a cursor value you can use to page through large result sets. Use the size parameter to control the number of hits to include in each response. You can specify either the cursor or start parameter in a request; they are mutually exclusive. To get the first cursor, set the cursor value to initial. In subsequent requests, specify the cursor value returned in the hits section of the response. For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.<br>**Default**: <code>None</code> |
| <code>expr</code> | <code>str \| None</code> | Defines one or more numeric expressions that can be used to sort results or specify search or filter criteria. You can also specify expressions as return fields. You specify the expressions in JSON using the form {"EXPRESSIONNAME":"EXPRESSION"}. You can define and use multiple expressions in a search request. For example: {"expression1":"_score*rating", "expression2":"(1/rank)*year"} For information about the variables, operators, and functions you can use in expressions, see Writing Expressions in the Amazon CloudSearch Developer Guide.<br>**Default**: <code>None</code> |
| <code>facet</code> | <code>str \| None</code> | Specifies one or more fields for which to get facet information, and options that control how the facet information is returned. Each specified field must be facet-enabled in the domain configuration. The fields and options are specified in JSON using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify the following faceting options: buckets specifies an array of the facet values or ranges to count. Ranges are specified using the same syntax that you use to search for a range of values. For more information, see Searching for a Range<br>**Default**: <code>None</code> |
| <code>fq</code> | <code>str \| None</code> | Specifies a structured query that filters the results of a search without affecting how the results are scored and sorted. You use filterQuery in conjunction with the query parameter to filter the documents that match the constraints specified in the query parameter. Specifying a filter controls only which matching documents are included in the results, it has no effect on how they are scored and sorted. The filterQuery parameter supports the full structured query syntax. For more information about using filters, see Filtering Matching Documents in the Amazon CloudSearch Developer Guide.<br>**Default**: <code>None</code> |
| <code>highlight</code> | <code>str \| None</code> | Retrieves highlights for matches in the specified text or text-array fields. Each specified field must be highlight enabled in the domain configuration. The fields and options are specified in JSON using the form {"FIELD":{"OPTION":VALUE,"OPTION:"STRING"},"FIELD":{"OPTION":VALUE,"OPTION":"STRING"}}. You can specify the following highlight options: format: specifies the format of the data in the text field: text or html. When data is returned as HTML, all non-alphanumeric characters are encoded. The default is html. max_phrases: specifies the maximum number of occurrences of the search term(s)<br>**Default**: <code>None</code> |
| <code>partial</code> | <code>bool \| None</code> | Enables partial results to be returned if one or more index partitions are unavailable. When your search index is partitioned across multiple search instances, by default Amazon CloudSearch only returns results if every partition can be queried. This means that the failure of a single search instance can result in 5xx (internal server) errors. When you enable partial results, Amazon CloudSearch returns whatever results are available and includes the percentage of documents searched in the search results (percent-searched). This enables you to more gracefully degrade your users' search experien<br>**Default**: <code>None</code> |
| <code>q_options</code> | <code>str \| None</code> | Configures options for the query parser specified in the queryParser parameter. You specify the options in JSON using the following form {"OPTION1":"VALUE1","OPTION2":VALUE2"..."OPTIONN":"VALUEN"}. The options you can configure vary according to which parser you use: defaultOperator: The default operator used to combine individual terms in the search string. For example: defaultOperator: 'or'. For the dismax parser, you specify a percentage that represents the percentage of terms in the search string (rounded down) that must match, rather than a default operator. A value of 0% is the equivalen<br>**Default**: <code>None</code> |
| <code>q_parser</code> | <code>[QParserOrStr](amazon_cloudsearch/models/enums/q_parser.py) \| None</code> | Specifies which query parser to use to process the request. If queryParser is not specified, Amazon CloudSearch uses the simple query parser. Amazon CloudSearch supports four query parsers: simple: perform simple searches of text and text-array fields. By default, the simple query parser searches all text and text-array fields. You can specify which fields to search by with the queryOptions parameter. If you prefix a search term with a plus sign (+) documents must contain the term to be considered a match. (This is the default, unless you configure the default operator with the queryOptions pa<br>**Default**: <code>None</code> |
| <code>return_</code> | <code>str \| None</code> | Specifies the field and expression values to include in the response. Multiple fields or expressions are specified as a comma-separated list. By default, a search response includes all return enabled fields (_all_fields). To return only the document IDs for the matching documents, specify _no_fields. To retrieve the relevance score calculated for each document, specify _score.<br>**Default**: <code>None</code> |
| <code>size</code> | <code>int \| None</code> | Specifies the maximum number of search hits to include in the response.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>str \| None</code> | Specifies the fields or custom expressions to use to sort the search results. Multiple fields or expressions are specified as a comma-separated list. You must specify the sort direction (asc or desc) for each field; for example, year desc,title asc. To use a field to sort results, the field must be sort-enabled in the domain configuration. Array type fields cannot be used for sorting. If no sort parameter is specified, results are sorted by their default relevance scores in descending order: _score desc. You can also sort by document ID (_id asc) and version (_version desc). For more informati<br>**Default**: <code>None</code> |
| <code>start</code> | <code>int \| None</code> | Specifies the offset of the first search hit you want to return. Note that the result set is zero-based; the first result is at index 0. You can specify either the start or cursor parameter in a request, they are mutually exclusive. For more information, see Paginating Results in the Amazon CloudSearch Developer Guide.<br>**Default**: <code>None</code> |
| <code>stats</code> | <code>str \| None</code> | Specifies one or more fields for which to get statistics information. Each specified field must be facet-enabled in the domain configuration. The fields are specified in JSON using the form: {"FIELD-A":{},"FIELD-B":{}} There are currently no options supported for statistics.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;[SearchResponse](amazon_cloudsearch/models/search_response.py), [SearchErrorBody](amazon_cloudsearch/errors/search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchResponse](amazon_cloudsearch/models/search_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchErrorBody](amazon_cloudsearch/errors/search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SearchException](amazon_cloudsearch/models/search_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def suggest(q: str, suggester: str, *, size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SuggestResponse, SuggestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves autocomplete suggestions for a partial query string. You can use suggestions enable you to display likely matches before users finish typing. In Amazon CloudSearch, suggestions are based on the contents of a particular text field. When you request suggestions, Amazon CloudSearch finds all of the documents whose values in the suggester field start with the specified query string. The beginning of the field must match the query string to be considered a match. For more information about configuring suggesters and retrieving suggestions, see Getting Suggestions in the Amazon CloudSearch Developer Guide. The endpoint for submitting Suggest requests is domain-specific. You submit suggest requests to a domain's search endpoint. To get the search endpoint for your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon CloudSearch console.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.suggest("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuggestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuggestErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.suggest("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SuggestResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SuggestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Specifies the string for which you want to get suggestions. |
| <code>suggester</code> | <code>str</code> | Specifies the name of the suggester to use to find suggested matches. |
| <code>size</code> | <code>int \| None</code> | Specifies the maximum number of suggestions to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;[SuggestResponse](amazon_cloudsearch/models/suggest_response.py), [SuggestErrorBody](amazon_cloudsearch/errors/suggest_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SuggestResponse](amazon_cloudsearch/models/suggest_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SuggestErrorBody](amazon_cloudsearch/errors/suggest_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SearchException](amazon_cloudsearch/models/search_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_availability_options(body: ActionUpdateAvailabilityOptionsRequest | ActionUpdateAvailabilityOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAvailabilityOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures the availability options for a domain. Enabling the Multi-AZ option expands an Amazon CloudSearch domain to an additional Availability Zone in the same Region to increase fault tolerance in the event of a service disruption. Changes to the Multi-AZ option can take about half an hour to become active. For more information, see Configuring Availability Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_availability_options(
    ActionUpdateAvailabilityOptionsRequest(domain_name="some example string", multi_az=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAvailabilityOptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_availability_options(
    ActionUpdateAvailabilityOptionsRequest(domain_name="some example string", multi_az=True)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAvailabilityOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateAvailabilityOptionsRequest](amazon_cloudsearch/models/action_update_availability_options_request.py) \| [ActionUpdateAvailabilityOptionsRequestDict](amazon_cloudsearch/models/action_update_availability_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [UpdateAvailabilityOptionsErrorBody](amazon_cloudsearch/errors/update_availability_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAvailabilityOptionsErrorBody](amazon_cloudsearch/errors/update_availability_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_endpoint_options(body: ActionUpdateDomainEndpointOptionsRequest | ActionUpdateDomainEndpointOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDomainEndpointOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the domain's endpoint options, specifically whether all requests to the domain must arrive over HTTPS. For more information, see Configuring Domain Endpoint Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_domain_endpoint_options(
    ActionUpdateDomainEndpointOptionsRequest(
        domain_name="some example string", domain_endpoint_options=DomainEndpointOptions()
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainEndpointOptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_domain_endpoint_options(
    ActionUpdateDomainEndpointOptionsRequest(
        domain_name="some example string", domain_endpoint_options=DomainEndpointOptions()
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainEndpointOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateDomainEndpointOptionsRequest](amazon_cloudsearch/models/action_update_domain_endpoint_options_request.py) \| [ActionUpdateDomainEndpointOptionsRequestDict](amazon_cloudsearch/models/action_update_domain_endpoint_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [UpdateDomainEndpointOptionsErrorBody](amazon_cloudsearch/errors/update_domain_endpoint_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDomainEndpointOptionsErrorBody](amazon_cloudsearch/errors/update_domain_endpoint_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scaling_parameters(body: ActionUpdateScalingParametersRequest | ActionUpdateScalingParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateScalingParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures scaling parameters for a domain. A domain's scaling parameters specify the desired search instance type and replication count. Amazon CloudSearch will still automatically scale your domain based on the volume of data and traffic, but not below the desired instance type and replication count. If the Multi-AZ option is enabled, these values control the resources used per Availability Zone. For more information, see Configuring Scaling Options in the Amazon CloudSearch Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_scaling_parameters(
    ActionUpdateScalingParametersRequest(domain_name="some example string", scaling_parameters=ScalingParameters())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScalingParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_scaling_parameters(
    ActionUpdateScalingParametersRequest(domain_name="some example string", scaling_parameters=ScalingParameters())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScalingParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateScalingParametersRequest](amazon_cloudsearch/models/action_update_scaling_parameters_request.py) \| [ActionUpdateScalingParametersRequestDict](amazon_cloudsearch/models/action_update_scaling_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [UpdateScalingParametersErrorBody](amazon_cloudsearch/errors/update_scaling_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateScalingParametersErrorBody](amazon_cloudsearch/errors/update_scaling_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_service_access_policies(body: ActionUpdateServiceAccessPoliciesRequest | ActionUpdateServiceAccessPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateServiceAccessPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures the access rules that control access to the domain's document and search endpoints. For more information, see Configuring Access for an Amazon CloudSearch Domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_service_access_policies(
    ActionUpdateServiceAccessPoliciesRequest(domain_name="some example string", access_policies="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceAccessPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_service_access_policies(
    ActionUpdateServiceAccessPoliciesRequest(domain_name="some example string", access_policies="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateServiceAccessPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionUpdateServiceAccessPoliciesRequest](amazon_cloudsearch/models/action_update_service_access_policies_request.py) \| [ActionUpdateServiceAccessPoliciesRequestDict](amazon_cloudsearch/models/action_update_service_access_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;None, [UpdateServiceAccessPoliciesErrorBody](amazon_cloudsearch/errors/update_service_access_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateServiceAccessPoliciesErrorBody](amazon_cloudsearch/errors/update_service_access_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_documents(content_type: ContentTypeOrStr, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UploadDocumentsResponse, UploadDocumentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts a batch of documents to a search domain for indexing. A document batch is a collection of add and delete operations that represent the documents you want to add, update, or delete from your domain. Batches can be described in either JSON or XML. Each item that you want Amazon CloudSearch to return as a search result (such as a product) is represented as a document. Every document has a unique ID and one or more fields that contain the data that you want to search and return in results. Individual documents cannot contain more than 1 MB of data. The entire batch cannot exceed 5 MB. To get the best possible upload performance, group add and delete operations in batches that are close the 5 MB limit. Submitting a large volume of single-document batches can overload a domain's document service. The endpoint for submitting UploadDocuments requests is domain-specific. To get the document endpoint for your domain, use the Amazon CloudSearch configuration service DescribeDomains action. A domain's endpoints are also displayed on the domain dashboard in the Amazon CloudSearch console. For more information about formatting your data for Amazon CloudSearch, see Preparing Your Data in th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upload_documents(ContentType.APPLICATION_JSON)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UploadDocumentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadDocumentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upload_documents(ContentType.APPLICATION_JSON)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UploadDocumentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadDocumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>content_type</code> | <code>[ContentTypeOrStr](amazon_cloudsearch/models/enums/content_type.py)</code> | The format of the batch you are uploading. Amazon CloudSearch supports two document batch formats: application/json application/xml |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloudsearch/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cloudsearch/core/results.py)&#91;[UploadDocumentsResponse](amazon_cloudsearch/models/upload_documents_response.py), [UploadDocumentsErrorBody](amazon_cloudsearch/errors/upload_documents_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UploadDocumentsResponse](amazon_cloudsearch/models/upload_documents_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UploadDocumentsErrorBody](amazon_cloudsearch/errors/upload_documents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[DocumentServiceException](amazon_cloudsearch/models/document_service_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloudsearch/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

