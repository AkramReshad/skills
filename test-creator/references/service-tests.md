# Service tests

Describe the decision as a starting state, a collaborator outcome, and the effects the service must produce or suppress. Invoke the real use case through its public entry point. Keep its domain rules real. Use a stateful fake for storage when the decision depends on a previous write and a scripted double for an external outcome.

## Verify the decision and its effects

Give distinct values to fields the service could confuse. Capture outgoing commands at the receiving boundary. Inspect the stored result through a fresh read, especially if mutating a shared object could make an unsaved change look persisted.

Suppose checkout charges the outstanding balance and records the gateway receipt. The store below returns detached copies and persists only explicit writes.

```text
test "checkout charges only the remaining balance":
    orders = memoryStore(order(id="o7", total=1200, credit=200, state="open"))
    gateway = recordingGateway(acceptWithReceipt="r9")
    checkout = Checkout(orders, gateway)

    result = checkout.pay("o7")

    assert result == Paid("r9")
    assert gateway.charges == [Charge(orderId="o7", cents=1000)]
    assert orders.read("o7").receipt == "r9"
```

The exact charge list catches duplicate charges and charging the full total. The receipt check catches a successful response with a lost write. The service can change how it looks up the order without breaking the test.

## Drive failure at the collaborator

Start with an eligible order so the request reaches the failing dependency. Supply the failure the dependency actually exposes. Verify the service's translation or propagation of that failure and any required recovery.

```text
test "a declined charge leaves the order available for payment":
    orders = memoryStore(order(id="o7", total=1200, credit=200, state="open"))
    gateway = recordingGateway(declineWith="insufficient_funds")
    checkout = Checkout(orders, gateway)

    result = checkout.pay("o7")

    assert result == PaymentDeclined("insufficient_funds")
    assert orders.read("o7").state == "open"
    assert orders.read("o7").receipt == null
```

If the service owns retries, script a transient failure followed by success. Advance a controlled clock when delays matter. Check the same idempotency key reaches each attempt and only one payment is recorded when those guarantees belong to the service. Test exhaustion separately when it leads to a distinct terminal outcome.
