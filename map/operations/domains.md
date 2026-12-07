<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_cloudsearch/apis/domains.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.create_domain

- **Route**: `POST /?Action=CreateDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_domain(body: ActionCreateDomainRequest | ActionCreateDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDomainRequest` | `amazon_cloudsearch/models/action_create_domain_request.py` |
| `ActionCreateDomainRequestDict` | `amazon_cloudsearch/models/action_create_domain_request.py` |
| `CreateDomainErrorBody` | `amazon_cloudsearch/errors/create_domain_error.py` |

### client.domains.delete_domain

- **Route**: `POST /?Action=DeleteDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_domain(body: ActionDeleteDomainRequest | ActionDeleteDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDomainRequest` | `amazon_cloudsearch/models/action_delete_domain_request.py` |
| `ActionDeleteDomainRequestDict` | `amazon_cloudsearch/models/action_delete_domain_request.py` |
| `DeleteDomainErrorBody` | `amazon_cloudsearch/errors/delete_domain_error.py` |

### client.domains.describe_domains

- **Route**: `POST /?Action=DescribeDomains`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_domains(body: ActionDescribeDomainsRequest | ActionDescribeDomainsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDomainsErrorBody]`
- **Error**: `DescribeDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDomainsRequest` | `amazon_cloudsearch/models/action_describe_domains_request.py` |
| `ActionDescribeDomainsRequestDict` | `amazon_cloudsearch/models/action_describe_domains_request.py` |
| `DescribeDomainsErrorBody` | `amazon_cloudsearch/errors/describe_domains_error.py` |

### client.domains.index_documents

- **Route**: `POST /?Action=IndexDocuments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def index_documents(body: ActionIndexDocumentsRequest | ActionIndexDocumentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IndexDocumentsErrorBody]`
- **Error**: `IndexDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionIndexDocumentsRequest` | `amazon_cloudsearch/models/action_index_documents_request.py` |
| `ActionIndexDocumentsRequestDict` | `amazon_cloudsearch/models/action_index_documents_request.py` |
| `IndexDocumentsErrorBody` | `amazon_cloudsearch/errors/index_documents_error.py` |

