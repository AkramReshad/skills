# Unit tests

Call the smallest public operation that owns the rule. Construct real values and pass fixed inputs directly. If the rule uses today's date, supply a known date through the existing clock or date parameter. Keep storage and transport setup out of the example.

## Pick inputs that distinguish competing rules

Write down what changes at the boundary and the smallest meaningful step in the input domain. Choose values where a plausible wrong rule gives a different result. Derive expected values by hand from the contract. Reusing the production calculation in the assertion can reproduce the same bug.

Suppose shipping costs 500 cents and becomes free at a discounted subtotal of 5,000 cents. Use a named case for each decision.

```text
case "one cent short"       subtotal=4999  discount=0    expected=500
case "exactly eligible"     subtotal=5000  discount=0    expected=0
case "discount drops below" subtotal=5100  discount=101  expected=500

for each case as a separate test:
    fee = shippingFee(subtotalCents=subtotal, discountCents=discount)
    assert fee == expected
```

The equality case catches a strict comparison. The third case catches eligibility calculated before applying the discount. A higher subtotal can share the same outcome as the equality case without exercising a new rule.

## Test invariants with an independent check

For algorithms with many valid inputs, identify a property that must hold across them. Constrain generated inputs to the supported domain and retain the seed or smallest failing input. Pair a property with a worked result when the property admits incorrect answers.

For a splitter that assigns leftover cents to the earliest recipients, preserving the total alone would allow one recipient to receive everything.

```text
test "the first two recipients get the extra cents":
    assert splitCents(10, 4) == [3, 3, 2, 2]

for each generated nonnegative total and supported positive recipient count n:
    shares = splitCents(total, n)
    assert length(shares) == n
    assert sum(shares) == total
    assert max(shares) - min(shares) <= 1
```

The worked result fixes the allocation order. The property catches dropped remainders and uneven distributions across other group sizes.
