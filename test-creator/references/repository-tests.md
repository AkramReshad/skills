# Repository tests

Use the project's migrated test database. Match the production engine and relevant settings when the result depends on collation, constraints, locking, or dialect-specific SQL. Seed through an independent fixture path so a matching mistake in the reader and writer cannot cancel out.

## Build a dataset that exposes an incorrect query

Include a row that must match and a near miss for each predicate at risk. For ordered results, choose values that distinguish the specified ordering from common alternatives. Assert the complete sequence of identifiers, including multiplicity. Compare unordered collections with multiplicity preserved when ordering is unspecified.

Suppose open invoices are scoped to a tenant and ordered by due date, then ID, both ascending.

```text
test "open invoices stay tenant-scoped and use ID to break due-date ties":
    insertInvoices([
        (id=8, tenant="A", state="open", due="2026-06-01"),
        (id=3, tenant="A", state="open", due="2026-06-01"),
        (id=1, tenant="A", state="open", due="2026-06-02"),
        (id=4, tenant="B", state="open", due="2026-06-01"),
        (id=5, tenant="A", state="paid", due="2026-06-01")
    ])

    rows = invoices.listOpen(tenant="A")

    assert ids(rows) == [3, 8, 1]
```

Omitting either filter admits a specific extra row. Sorting by ID alone puts 1 first. An engine may happen to return ties in the expected order even when a tie-breaker is missing. For cursor pagination, put a page boundary inside the tie and check successive pages for missing or repeated IDs.

## Verify writes and transaction boundaries

Flush pending writes and read through a fresh session or direct query to avoid cached state. For a commit guarantee, read from a separate connection after commit. Use test rollback for cleanup only when all writes participate in that transaction. Isolate committed fixtures with a disposable schema or scoped cleanup that runs on failure.

For an atomic transfer, seed committed balances of 100 and 40. Arrange a real constraint that rejects the destination update after the debit succeeds, such as a destination balance limit of 50.

```text
test "a rejected credit rolls back the debit":
    expect DestinationLimitExceeded:
        transfers.move(source="A", destination="B", amount=20)

    with freshConnection() as db:
        assert db.balances(["A", "B"]) == {"A": 100, "B": 40}
```

Confirm the fixture reaches the second write. An early validation error cannot demonstrate rollback. Let the repository finish its own transaction before checking balances, and perform cleanup afterward.
