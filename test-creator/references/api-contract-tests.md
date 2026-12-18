# API and contract tests

Exercise the public interface in the format a client sends. Use the project's test client with the real route, middleware, binding, and response serialization relevant to the contract. Supply valid credentials and required headers unless they are the subject of the test. Stub downstream work at the application boundary when its implementation is unrelated.

## Check what crosses the wire

Build the request from public field names and literal wire values. Inspect the decoded response with a generic parser. Sharing the application's model or serializer on both sides can hide an incompatible rename or conversion. Check only guaranteed fields, types, headers, and omissions. Assert the entire key set when the schema is closed.

Suppose a quote endpoint accepts decimal strings. Its closed response schema allows only `total`, a string with two decimal places. Its internal cost must stay private.

```text
test "a quote preserves decimal precision and hides internal cost":
    pricing = recordingPricing(returning=Quote(totalCents=1250, costCents=900))
    client = appClient(pricing=pricing, identity=customer)

    response = client.post("/quotes", json={"unit_price": "6.25", "quantity": 2})

    assert response.status == 200
    assert response.mediaType == "application/json"
    assert pricing.requests == [PriceRequest(unitCents=625, quantity=2)]
    body = parseJson(response.bytes)
    assert body == {"total": "12.50"}
```

The recorded request catches an input conversion error even though the stub returns a fixed quote. Exact body equality catches a numeric response and any extra field, including internal cost under any spelling.

## Isolate the reason for rejection

Change one aspect of a valid request. Assert the specific status, stable error code, and affected field. Check human-readable wording only if clients rely on it. When rejection must prevent a write or charge, verify that effect at its owner.

```text
test "zero quantity is rejected before pricing":
    pricing = recordingPricing()
    client = appClient(pricing=pricing, identity=customer)

    response = client.post("/quotes", json={"unit_price": "6.25", "quantity": 0})

    assert response.status == 422
    error = parseJson(response.bytes)["error"]
    assert error["code"] == "must_be_positive"
    assert error["field"] == "quantity"
    assert pricing.requests == []
```

A generic error assertion could pass on an authentication failure. Exercise missing, null, and empty values separately only where the public contract distinguishes them.

For a consumer contract, exercise the real client against a controlled provider response and verify the resulting domain value or error. When the project supports provider verification, replay the same interaction against the real provider handler with the agreed provider state. A stub alone establishes only the consumer's expectations.
