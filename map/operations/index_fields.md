<!-- Generated file — do not edit; regenerated with the SDK. -->

# IndexFields — operations

Accessor: `client.index_fields` · Source: `amazon_cloudsearch/apis/index_fields.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.index_fields.define_index_field

- **Route**: `POST /?Action=DefineIndexField`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def define_index_field(body: ActionDefineIndexFieldRequest | ActionDefineIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DefineIndexFieldErrorBody]`
- **Error**: `DefineIndexFieldErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDefineIndexFieldRequest` | `amazon_cloudsearch/models/action_define_index_field_request.py` |
| `ActionDefineIndexFieldRequestDict` | `amazon_cloudsearch/models/action_define_index_field_request.py` |
| `DefineIndexFieldErrorBody` | `amazon_cloudsearch/errors/define_index_field_error.py` |

### client.index_fields.delete_index_field

- **Route**: `POST /?Action=DeleteIndexField`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_index_field(body: ActionDeleteIndexFieldRequest | ActionDeleteIndexFieldRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIndexFieldErrorBody]`
- **Error**: `DeleteIndexFieldErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteIndexFieldRequest` | `amazon_cloudsearch/models/action_delete_index_field_request.py` |
| `ActionDeleteIndexFieldRequestDict` | `amazon_cloudsearch/models/action_delete_index_field_request.py` |
| `DeleteIndexFieldErrorBody` | `amazon_cloudsearch/errors/delete_index_field_error.py` |

### client.index_fields.describe_index_fields

- **Route**: `POST /?Action=DescribeIndexFields`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_index_fields(body: ActionDescribeIndexFieldsRequest | ActionDescribeIndexFieldsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIndexFieldsErrorBody]`
- **Error**: `DescribeIndexFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeIndexFieldsRequest` | `amazon_cloudsearch/models/action_describe_index_fields_request.py` |
| `ActionDescribeIndexFieldsRequestDict` | `amazon_cloudsearch/models/action_describe_index_fields_request.py` |
| `DescribeIndexFieldsErrorBody` | `amazon_cloudsearch/errors/describe_index_fields_error.py` |

