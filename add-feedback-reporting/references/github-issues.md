# GitHub issue tracker

## Request

```
POST https://api.github.com/repos/{owner}/{name}/issues
Authorization: Bearer <token>
Accept: application/vnd.github+json
X-GitHub-Api-Version: 2022-11-28

{ "title": "...", "body": "...", "labels": ["bug", "user-report"] }
```

Use a bounded timeout (about 10 seconds). Read `number` from the JSON response.

## Status mapping

| Outcome | Result |
| --- | --- |
| `201` with an integer `number` | submitted |
| `201` without a readable `number` | `feedback_error` |
| `429` or any `5xx` | `feedback_unavailable` |
| any other `4xx` (401, 403, 404, 410, 422) | `feedback_error` |
| connection error, timeout, TLS failure | `feedback_unavailable` |

Log the status and a short cause for every failure. Never log the token or forward GitHub's body to
the client.

## Token

Create a fine-grained personal access token at GitHub → Settings → Developer settings →
Fine-grained tokens:

- Resource owner: the repository owner.
- Repository access: only the feedback repository.
- Permissions: Issues → Read and write. Nothing else.
- Expiration: the longest the owner accepts; record the expiry date in the operations docs.

Store it as `GITHUB_FEEDBACK_TOKEN` in the deployed environment's secret store. Local development
can use a developer's own token or leave both keys unset to exercise the unavailable state.

## Labels

GitHub creates missing labels when an authorized issue request names them. Create `user-report`
in the repository ahead of time if it should have a specific color or description.
