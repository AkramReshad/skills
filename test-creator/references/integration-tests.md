# Integration tests

Name the incompatibility the test should expose and trace the shortest path from a real input to an observable downstream effect. Keep the components that exchange data, their production wiring, and the relevant infrastructure real. Substitute unrelated dependencies beyond that path.

## Own the environment

Use the project's isolated harness. Allocate a unique namespace for each run, register cleanup as resources are acquired, and wait for readiness before sending input. Stop background workers before releasing their queues or storage. Shared infrastructure can stay running when each test owns its data and subscriptions.

For asynchronous work, prefer a completion signal tied to the operation. Otherwise poll a read-only observation with a deadline based on the harness timeout. Retry only the pending condition. Surface terminal errors immediately and report the correlation ID, last observation, and worker error on timeout.

## Follow a message through the system

Suppose accepting an order publishes an event that a fulfillment worker consumes. A change to the event routing key could leave orders accepted without creating shipments.

```text
test "an accepted order reaches fulfillment with its item quantity":
    with isolatedHarness(broker=realBroker, database=migratedDatabase) as env:
        env.startOrderService()
        env.startFulfillmentWorker()
        env.waitUntilSubscribed(timeout=startupDeadline)
        orderId = uniqueId()

        env.orders.accept(orderId, items=[Item("sku7", 3)])

        shipment = awaitUntil(
            read=lambda: env.db.shipmentFor(orderId),
            pending=lambda row: row == null,
            failOn=env.workerFailureFor(orderId),
            timeout=deliveryDeadline,
            diagnosticContext=orderId
        )
        assert shipment.items == [Item("sku7", 3)]
```

The harness uses the application's routing configuration inside the isolated namespace. Manually connecting the publisher to a test queue could hide the routing defect. The unique order ID prevents an earlier shipment from satisfying the wait. A wrong quantity fails immediately once the completed shipment appears.

## Prove recovery at a known point

For a redelivery guarantee, use the harness to trigger the precise failure window. For example, interrupt processing after the shipment commits and before acknowledgement. Wait for confirmed redelivery and successful acknowledgement, then query all shipments for the order and assert exactly one exists. A count taken after the first insert could pass before a duplicate arrives.

If the harness can only replay the same event ID twice, wait for both processing attempts to finish. Scope the claim to duplicate handling. Broker recovery requires evidence of actual redelivery.
