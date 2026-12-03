# Frontend-only project board

Use the [small frontend](../assets/board-frontend/index.html), its [handlers](../assets/board-frontend/board.js), the [completed action map](../assets/frontend-inventory.csv) and the [scenario manifest](../assets/endpoint-manifest.example.json) together. These fixtures define the input for a backend reconstruction exercise. All identities, data and business rules below are synthetic. The HTML expects a local same-origin API. File preview alone cannot verify persistence or sign-in.

## Trace one gesture to durable state

1. Opening the page calls the list adapter immediately. Refresh, successful sign-in, a committed edit and a changed permission all call that same adapter. A single endpoint therefore has five consumer IDs.
2. A member sees Edit only when the returned item grants the affordance. Opening the editor and cancelling change local state. Saving reads the selected ID, edited label and original version. The JS establishes the request shape. It cannot establish who is allowed to edit.
3. Propose a policy such as active owner in the same workspace. Resolve an ambiguous collaborator role with the product owner before granting writes. While it is unresolved, implement the read-only route and retain an explicit gap for the disputed action.
4. Persist the record with project ID, workspace ID, owner ID, name and integer version. Apply authorization and version precondition to the update within one transaction. Exactly one of two simultaneous writes from version 7 may advance it to 8. Both browser sessions must eventually display the saved version.
5. After save, read back through the same list adapter. Keep the typed name available after a conflict. When access is lost, discard the private editor and refresh the visible list. Rejecting an update must leave the stored record, version and downstream events unchanged.

## One URL across sessions

| Operation | Proposed contract | Observable evidence |
|---|---|---|
| GET /v1/projects with no session | 200, return public summaries. Omit owner-only fields. | No edit action. A guest cannot inherit another session's cached list. |
| Same GET with a member session | 200, list only permitted rows. Editable entries also carry version and canEdit. | An editable item opens locally. A read-only item has no edit control. |
| Same GET with a presented expired session | 401 under this contract. An anonymous visit and an invalid presented session are distinct. | Clear old rows, prompt sign-in and avoid rendering private cached data. |
| Same GET with no visible records | 200 with an empty items array for a valid guest/member context. | Render a genuine empty state without a spinner or an error. |

For the sample service use a private/no-store cache policy as a simple initial choice. If public caching is introduced, split the anonymous cache from all authenticated representations and verify two sessions back to back. Assemble public response fields from an explicit projection.

## Two accepted shapes for one submission

| JSON body of POST /v1/session | Expected result in the example | Side effect |
|---|---|---|
| `{"method":"link","email":"member@example.test"}` | 202 with the same response for known and unknown addresses | A known eligible address queues a single disposable test message. Neither case creates a session. |
| `{"method":"password","email":"member@example.test","password":"synthetic-example-only"}` | 200 with a correct fixture, 401 for mismatch or unknown account | Rotate the local session only on success. |
| Link shape with a password, unsupported method, or absent email | 422 | No session, message or account mutation. |
| Any valid shape with an existing valid session | 200 under this sample policy | Keep the current identity. A separate explicit flow would handle account switching. |
| Malformed JSON with an available quota | 400 | No mutation. Malformed bytes never reach the field validator. |
| Request with exhausted test quota | 429, include the contract's retry information | No credential validation, session creation or mail. |

Separate browser validation from server validation. UI controls produce only some shapes. Encode other cases as bounded local provider tests. For email links test request acknowledgement separately from subsequent token redemption. Define redemption expiry, single-use state and session rotation if that flow enters scope. Keep real credentials and delivery providers outside the fixture.

## PATCH /v1/projects/{id}

For the fixture, accept exactly `displayName` (1–80 Unicode code points, after the agreed normalization) and a nonnegative integer `version`. Both fields are required. Settle the unit with the client: HTML maxlength counts UTF-16 code units, which can differ for emoji. Keep a boundary case for a string that demonstrates the difference. Decide whether to change the client limit or provide a clearer server error.

| Input or event | Provider expectation | UI and persistence check |
|---|---|---|
| Owner, current version, valid name | 200, committed new name/version | Reload and re-open. Exactly one write. |
| Anonymous or expired | 401 | Refresh identity, clear private controls, zero writes. |
| Other owner, tenant, or inaccessible ID | Consistent 404 | No record fields, no write. |
| Valid scope, bad JSON / wrong shape | 400 / 422 respectively | Store the old name. Distinguish field feedback from a network retry. |
| Stale version or a retried already-committed edit | 409 under the version-in-body contract | Preserve draft. Fetch canonical version before choosing whether to retry. |
| Two writers using the same old version | One success and one conflict | One version increment and at most one associated domain event. |
| Connection lost after commit | Client cannot infer commit from a timeout | Read state before resubmitting. Never claim the first write failed without evidence. |

The sample pairwise manifest covers selected partitions. Extend it for absent resource, extra headers, transport type, Unicode and concurrent delivery before claiming coverage of these additional rules. Split wire-format tests from domain-state tests when a partition cannot occur together, e.g. a parsed missing field inside malformed bytes. The planner's pair count is a count of declared labels.

## Ordered expectations

Put the highest-precedence failure first. Conditions across different dimensions are AND. Values listed for one dimension are OR. A final empty condition supplies the fallback. Every outcome contains result, response, effect and UI. Add an explicit high-risk tuple for any rule the pairwise rows miss. A high-risk tuple may also be the baseline or a one-dimension case and retains its high-risk marker. Legacy manifests without outcomes can still produce a plan with unresolved expectations. The combined review reports them.

## From plan to proof

Select a real route handler and disposable database. Seed a guest, owner, same-tenant reader and different tenant in independent browser contexts. Freeze the test clock where session expiry matters. For each case, arrange fixture state, exercise the real request, validate the allowlisted response and read durable state from a separate transaction. Exercise the UI branch with a keyboard as well as the default pointer path when applicable. Keep evidence under the scenario ID. Reset the fixture between cases. Use a synchronized start barrier for a race instead of assuming sequential retries prove concurrency.

For example, two writers both read version 7. Submit their updates in parallel, collect both responses and read the saved record in a fresh transaction. Expect the unordered status set {200, 409}, version 8, the winning name and one event if events are enabled. Run the same journey through a reload to catch stale UI caches.

## Offline practice run

From the skill folder:

```sh
python3 scripts/forge.py review assets/board-frontend --inventory assets/frontend-inventory.csv --manifest assets/endpoint-manifest.example.json --out board-review.json
```

Remove the expired-session Refresh row in a scratch copy of the CSV to see a required variant fail. Remove all Refresh rows to see the missing consumer as well. The manifest’s required_variants declares these actor/state obligations independently of the CSV. A source pointer verifies the file and line exist; the reviewer must still trace its actual meaning. Change one row to unresolved to see the review return exit 1. Change an outcome condition to an unknown dimension to see input validation return exit 2. All output paths must be fresh. The sample result counts executed application cases as zero.
