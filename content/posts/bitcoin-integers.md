---
date: 2026-11-22
topic: Bitcoin
---
# Formatting satoshis without floating point

A small formatting problem makes a nice exercise in integer arithmetic. Given 42,001 satoshis, how do you print the value in bitcoin with all eight decimal places?

Python’s `divmod` returns the quotient and remainder in one go. The quotient goes to the left of the decimal point. The remainder needs leading zeros.

```python
def format_btc(sats: int) -> str:
    whole, fraction = divmod(abs(sats), 100_000_000)
    sign = "-" if sats < 0 else ""
    return f"{sign}{whole}.{fraction:08d} BTC"

assert format_btc(42_001) == "0.00042001 BTC"
assert format_btc(-1) == "-0.00000001 BTC"
assert format_btc(100_000_000) == "1.00000000 BTC"
```

## The interesting case is minus one

Try `divmod(-1, 100_000_000)` in a Python shell. The result is `(-1, 99999999)`. That’s correct for floor division, but joining those two numbers with a dot would produce a very different amount.

Keeping the sign separate means the same padding rule works on both sides of zero.
