"""Courier shipping fee calculator.

Authoritative rules live in README.md:
  1. base fee: HK$25 for the first 1 kg
  2. extra weight: HK$6 per 0.5 kg above 1 kg, fractions of
     0.5 kg rounded UP to a full step
  3. fuel surcharge: 8% of the subtotal (base + extra)
  4. result rounded to 2 decimal places
"""
import math


def shipping_fee(weight_kg):
    base = 25
    extra_kg = max(0.0, weight_kg - 1)
    steps = int(extra_kg / 0.5)
    subtotal = base + steps * 6
    surcharge = base * 0.08
    return round(subtotal + surcharge, 2)


if __name__ == "__main__":
    print(shipping_fee(2.3))
    print(shipping_fee(3.0))
